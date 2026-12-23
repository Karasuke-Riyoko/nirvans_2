"""
AI Assessment engine endpoints: quiz generation from files/text, evaluation, and history.
"""

from __future__ import annotations

import json
import os

from flask import Blueprint, jsonify, request, Response

from .. import db
from ..ai import mcq
from ..ai.docx_export import create_quiz_docx
from .common import (_cache, ALLOWED_EXT, MAX_UPLOAD, current_official,
                     login_required)

assessments_bp = Blueprint("assessments", __name__)


def _to_int(value, default):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _docx_response(docx_bytes, title, fallback="assessment"):
    """Send a .docx with a header-safe filename (handles Hindi / non-ASCII titles)."""
    from urllib.parse import quote
    name = "".join(c if c.isalnum() or c in " ._-" else "_" for c in (title or fallback))[:50].strip() or fallback
    ascii_name = name.encode("ascii", "ignore").decode("ascii").strip(" ._") or fallback
    return Response(
        docx_bytes,
        mimetype="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        headers={"Content-Disposition":
                 f'attachment; filename="{ascii_name}.docx"; '
                 f"filename*=UTF-8''{quote(name + '.docx')}"},
    )


@assessments_bp.get("/api/assessments")
@login_required
def list_assessments():
    rows = db.query(
        "SELECT id, title, source_name, engine, score, created_at, submitted_at "
        "FROM assessments WHERE official_id = ? ORDER BY id DESC LIMIT 40",
        (current_official()["id"],))
    return jsonify({"assessments": rows})


@assessments_bp.post("/api/assessments/generate")
@login_required
def generate_assessment():
    o = current_official()
    text, source_name = "", "pasted text"

    if "file" in request.files:
        f = request.files["file"]
        ext = os.path.splitext(f.filename or "")[1].lower()
        if ext not in ALLOWED_EXT:
            return jsonify({"error": f"File type '{ext or 'unknown'}' is not allowed. "
                                     f"Allowed: {', '.join(sorted(ALLOWED_EXT))}"}), 400
        raw = f.read(MAX_UPLOAD + 1)
        if len(raw) > MAX_UPLOAD:
            return jsonify({"error": "File exceeds the 8 MB limit."}), 413
        try:
            text, how = mcq.extract_text(raw, f.filename)
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400
        source_name = f"{f.filename} ({how})"
        n = _to_int(request.form.get("count"), 10)
        difficulty = request.form.get("difficulty", "mixed")
        language = request.form.get("language", "en")
        title = request.form.get("title") or f.filename
    else:
        data = request.get_json(silent=True) or {}
        text = data.get("text") or ""
        n = _to_int(data.get("count"), 10)
        difficulty = data.get("difficulty", "mixed")
        language = data.get("language", "en")
        title = data.get("title") or "Quiz from pasted material"
        source_name = data.get("source_name") or source_name

    if len((text or "").split()) < 30:
        return jsonify({"error": "Provide at least ~30 words of material so the engine "
                                 "has something to work with."}), 400

    try:
        import random
        seed = _to_int(request.form.get("seed") or (request.get_json(silent=True) or {}).get("seed"), 0) \
            or random.randint(1, 1_000_000_000)
        result = mcq.generate_questions(text, n=max(3, min(n, 25)),
                                        seed=seed,
                                        difficulty=difficulty, source_name=source_name,
                                        language=language)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    meta = {k: result[k] for k in ("engine", "warning", "source", "sentences_analysed",
                                   "words_analysed", "competencies", "difficulty_mix", "language")}
    aid = db.execute(
        "INSERT INTO assessments (official_id, title, source_name, engine, "
        "questions_json, meta_json, created_at) VALUES (?,?,?,?,?,?,?)",
        (o["id"], title[:200], source_name[:250], result["engine"],
         json.dumps(result["questions"]), json.dumps(meta), db.now_iso()))
    db.log(o["id"], "assessment.generate", {"id": aid, "engine": result["engine"]})

    # Questions go to the client without the answer key.
    public = [{k: v for k, v in q.items()
               if k not in ("answer_index", "answer", "explanation", "source_sentence")}
              for q in result["questions"]]
    return jsonify({"assessment_id": aid, "questions": public, **meta})


@assessments_bp.post("/api/assessments/<int:aid>/submit")
@login_required
def submit_assessment(aid):
    o = current_official()
    row = db.query("SELECT * FROM assessments WHERE id=? AND official_id=?",
                   (aid, o["id"]), one=True)
    if not row:
        return jsonify({"error": "not found"}), 404
    responses = (request.get_json(silent=True) or {}).get("responses") or {}
    if not isinstance(responses, dict):
        responses = {}
    questions = json.loads(row["questions_json"])
    result = mcq.evaluate(questions, responses)

    db.execute("UPDATE assessments SET result_json=?, score=?, submitted_at=? WHERE id=?",
               (json.dumps(result), result["score_percent"], db.now_iso(), aid))

    # Feed measured competency scores back into the profile
    for cid, pct in result["competency_scores"].items():
        db.execute(
            "INSERT INTO competency_scores (official_id, competency_id, score, source, "
            "updated_at) VALUES (?,?,?,?,?) ON CONFLICT(official_id, competency_id) "
            "DO UPDATE SET score = (competency_scores.score + excluded.score)/2.0, "
            "source = excluded.source, updated_at = excluded.updated_at",
            (o["id"], cid, pct, f"assessment:{aid}", db.now_iso()))

    db.log(o["id"], "assessment.submit", {"id": aid, "score": result["score_percent"]})
    _cache.pop(o["id"], None)
    return jsonify(result)


@assessments_bp.get("/api/assessments/<int:aid>")
@login_required
def get_assessment(aid):
    o = current_official()
    row = db.query("SELECT * FROM assessments WHERE id=? AND official_id=?",
                   (aid, o["id"]), one=True)
    if not row:
        return jsonify({"error": "not found"}), 404

    questions = json.loads(row["questions_json"] or "[]")
    result = json.loads(row["result_json"]) if row["result_json"] else None
    meta = json.loads(row["meta_json"] or "{}")

    if result is None:
        public_q = [{k: v for k, v in q.items()
                     if k not in ("answer_index", "answer", "explanation", "source_sentence")}
                    for q in questions]
    else:
        public_q = questions

    resp = {
        "id": row["id"],
        "assessment_id": row["id"],
        "title": row["title"],
        "source_name": row["source_name"],
        "engine": row["engine"],
        "score": row["score"],
        "created_at": row["created_at"],
        "meta": meta,
        "result": result,
        "questions": public_q,
        **meta
    }
    return jsonify(resp)


@assessments_bp.get("/api/assessments/<int:aid>/export-docx")
@login_required
def export_assessment_docx(aid):
    o = current_official()
    row = db.query("SELECT * FROM assessments WHERE id=? AND official_id=?",
                   (aid, o["id"]), one=True)
    if not row:
        return jsonify({"error": "not found"}), 404

    questions = json.loads(row["questions_json"] or "[]")
    result = json.loads(row["result_json"]) if row["result_json"] else None
    meta = json.loads(row["meta_json"] or "{}")
    include_answers = result is not None or request.args.get("with_answers") == "1"

    docx_bytes = create_quiz_docx(
        title=row["title"],
        questions=questions,
        source_name=row["source_name"],
        meta=meta,
        result=result,
        official=o,
        include_answers=include_answers,
    )

    return _docx_response(docx_bytes, row["title"], f"assessment_{aid}")


@assessments_bp.post("/api/assessments/export-docx")
@login_required
def export_custom_docx():
    o = current_official()
    data = request.get_json(silent=True) or {}
    title = data.get("title") or "Statistical Competency Quiz"
    questions = data.get("questions") or []
    source_name = data.get("source_name") or "Training Material"
    meta = data.get("meta") or {}
    result = data.get("result")
    include_answers = bool(data.get("include_answers", False))

    if not questions:
        return jsonify({"error": "No questions provided to export."}), 400

    docx_bytes = create_quiz_docx(
        title=title,
        questions=questions,
        source_name=source_name,
        meta=meta,
        result=result,
        official=o,
        include_answers=include_answers,
    )

    return _docx_response(docx_bytes, title, "quiz")

