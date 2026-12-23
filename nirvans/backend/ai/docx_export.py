"""
Export quizzes, question papers, and evaluation reports to Microsoft Word (.docx)
using Python's standard library (zipfile + OpenXML). Zero external dependencies required.
"""

from __future__ import annotations

import html
import io
import os
import zipfile
from datetime import datetime


def _escape_xml(text: str) -> str:
    """Escape text for XML safely."""
    if not text:
        return ""
    text = str(text)
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


def create_quiz_docx(
    title: str,
    questions: list[dict],
    source_name: str = "",
    meta: dict | None = None,
    result: dict | None = None,
    official: dict | None = None,
    include_answers: bool = False,
) -> bytes:
    """
    Generate a formatted Microsoft Word (.docx) binary for an assessment / quiz.
    """
    meta = meta or {}
    official = official or {}
    dt_str = datetime.now().strftime("%d %B %Y, %I:%M %p")

    # Document properties and body paragraphs
    paragraphs = []

    # Title Banner
    paragraphs.append("""
    <w:p>
      <w:pPr>
        <w:jc w:val="center"/>
        <w:spacing w:after="80"/>
      </w:pPr>
      <w:r>
        <w:rPr>
          <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
          <w:b/>
          <w:color w:val="0B162C"/>
          <w:sz w:val="40"/>
        </w:rPr>
        <w:t>GOVERNMENT OF INDIA</w:t>
      </w:r>
    </w:p>
    <w:p>
      <w:pPr>
        <w:jc w:val="center"/>
        <w:spacing w:after="160"/>
      </w:pPr>
      <w:r>
        <w:rPr>
          <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
          <w:b/>
          <w:color w:val="0284C7"/>
          <w:sz w:val="28"/>
        </w:rPr>
        <w:t>Ministry of Statistics &amp; Programme Implementation (MoSPI)</w:t>
      </w:r>
    </w:p>
    <w:p>
      <w:pPr>
        <w:jc w:val="center"/>
        <w:spacing w:after="240"/>
      </w:pPr>
      <w:r>
        <w:rPr>
          <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
          <w:color w:val="64748B"/>
          <w:sz w:val="20"/>
        </w:rPr>
        <w:t>National Statistical Systems Capacity Building Framework · Nirvana AI Platform</w:t>
      </w:r>
    </w:p>
    """)

    # Divider line
    paragraphs.append("""
    <w:p>
      <w:pPr>
        <w:pBdr>
          <w:bottom w:val="single" w:sz="18" w:space="1" w:color="0284C7"/>
        </w:pBdr>
        <w:spacing w:after="200"/>
      </w:pPr>
    </w:p>
    """)

    # Assessment Heading
    clean_title = _escape_xml(title or "Statistical Competency Assessment")
    paragraphs.append(f"""
    <w:p>
      <w:pPr>
        <w:spacing w:before="100" w:after="100"/>
      </w:pPr>
      <w:r>
        <w:rPr>
          <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
          <w:b/>
          <w:color w:val="0F172A"/>
          <w:sz w:val="32"/>
        </w:rPr>
        <w:t>{clean_title}</w:t>
      </w:r>
    </w:p>
    """)

    # Meta Table (Candidate Info + Metadata)
    candidate_name = _escape_xml(official.get("name") or "Official Learner")
    designation = _escape_xml(official.get("designation") or official.get("role_name") or "Senior Statistical Officer")
    clean_source = _escape_xml(source_name or meta.get("source_name") or "Official Statistical Training Material")
    q_count = len(questions)

    paragraphs.append(f"""
    <w:tbl>
      <w:tblPr>
        <w:tblW w:w="5000" w:type="pct"/>
        <w:tblBorders>
          <w:top w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
          <w:left w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
          <w:bottom w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
          <w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
          <w:insideH w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>
          <w:insideV w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>
        </w:tblBorders>
      </w:tblPr>
      <w:tr>
        <w:tc><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="F8FAFC"/><w:tcW w:w="2500" w:type="pct"/></w:tcPr>
          <w:p><w:r><w:rPr><w:b/><w:sz w:val="20"/><w:color w:val="475569"/></w:rPr><w:t>Candidate Name:</w:t></w:r>
          <w:r><w:rPr><w:sz w:val="20"/></w:rPr><w:t> {candidate_name}</w:t></w:r></w:p>
        </w:tc>
        <w:tc><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="F8FAFC"/><w:tcW w:w="2500" w:type="pct"/></w:tcPr>
          <w:p><w:r><w:rPr><w:b/><w:sz w:val="20"/><w:color w:val="475569"/></w:rPr><w:t>Designation:</w:t></w:r>
          <w:r><w:rPr><w:sz w:val="20"/></w:rPr><w:t> {designation}</w:t></w:r></w:p>
        </w:tc>
      </w:tr>
      <w:tr>
        <w:tc><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="F8FAFC"/><w:tcW w:w="2500" w:type="pct"/></w:tcPr>
          <w:p><w:r><w:rPr><w:b/><w:sz w:val="20"/><w:color w:val="475569"/></w:rPr><w:t>Assessment Source:</w:t></w:r>
          <w:r><w:rPr><w:sz w:val="20"/></w:rPr><w:t> {clean_source}</w:t></w:r></w:p>
        </w:tc>
        <w:tc><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="F8FAFC"/><w:tcW w:w="2500" w:type="pct"/></w:tcPr>
          <w:p><w:r><w:rPr><w:b/><w:sz w:val="20"/><w:color w:val="475569"/></w:rPr><w:t>Generated Date:</w:t></w:r>
          <w:r><w:rPr><w:sz w:val="20"/></w:rPr><w:t> {dt_str}</w:t></w:r></w:p>
        </w:tc>
      </w:tr>
      <w:tr>
        <w:tc><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="F8FAFC"/><w:tcW w:w="2500" w:type="pct"/></w:tcPr>
          <w:p><w:r><w:rPr><w:b/><w:sz w:val="20"/><w:color w:val="475569"/></w:rPr><w:t>Total Questions:</w:t></w:r>
          <w:r><w:rPr><w:sz w:val="20"/></w:rPr><w:t> {q_count} Questions</w:t></w:r></w:p>
        </w:tc>
        <w:tc><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="F8FAFC"/><w:tcW w:w="2500" w:type="pct"/></w:tcPr>
          <w:p><w:r><w:rPr><w:b/><w:sz w:val="20"/><w:color w:val="475569"/></w:rPr><w:t>Maximum Score:</w:t></w:r>
          <w:r><w:rPr><w:sz w:val="20"/></w:rPr><w:t> 100% (Competency Benchmark: 70%)</w:t></w:r></w:p>
        </w:tc>
      </w:tr>
    </w:tbl>
    <w:p><w:pPr><w:spacing w:after="240"/></w:pPr></w:p>
    """)

    # Candidate instructions
    paragraphs.append("""
    <w:p>
      <w:pPr><w:spacing w:before="120" w:after="80"/></w:pPr>
      <w:r>
        <w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/><w:b/><w:color w:val="0F172A"/><w:sz w:val="24"/></w:rPr>
        <w:t>Instructions for Candidates:</w:t>
      </w:r>
    </w:p>
    <w:p>
      <w:pPr><w:spacing w:after="60"/></w:pPr>
      <w:r>
        <w:rPr><w:sz w:val="20"/><w:color w:val="334155"/></w:rPr>
        <w:t>1. Carefully examine each question and mark your selected answer in the brackets provided [   ].</w:t>
      </w:r>
    </w:p>
    <w:p>
      <w:pPr><w:spacing w:after="60"/></w:pPr>
      <w:r>
        <w:rPr><w:sz w:val="20"/><w:color w:val="334155"/></w:rPr>
        <w:t>2. Questions test grounded application under Bloom's Taxonomy (Understand, Apply, Analyze, Evaluate).</w:t>
      </w:r>
    </w:p>
    <w:p>
      <w:pPr><w:spacing w:after="180"/></w:pPr>
      <w:r>
        <w:rPr><w:sz w:val="20"/><w:color w:val="334155"/></w:rPr>
        <w:t>3. Once submitted on the platform, individual competency signals update your official NSSTA / iGOT profile.</w:t>
      </w:r>
    </w:p>
    <w:p>
      <w:pPr>
        <w:pBdr><w:bottom w:val="single" w:sz="6" w:space="1" w:color="E2E8F0"/></w:pBdr>
        <w:spacing w:after="240"/>
      </w:pPr>
    </w:p>
    """)

    # Questions Section
    for idx, q in enumerate(questions, 1):
        stem = _escape_xml(q.get("stem") or "")
        diff = _escape_xml(q.get("difficulty") or "Medium")
        bloom = _escape_xml(q.get("bloom") or "Apply")
        comps = q.get("competencies") or []
        comp_str = _escape_xml(comps[0].get("competency") if comps else "Statistical Competency")

        # Question Header (Q1, difficulty, bloom)
        paragraphs.append(f"""
        <w:p>
          <w:pPr>
            <w:spacing w:before="240" w:after="60"/>
          </w:pPr>
          <w:r>
            <w:rPr>
              <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
              <w:b/>
              <w:color w:val="0369A1"/>
              <w:sz w:val="24"/>
            </w:rPr>
            <w:t>Question {idx} </w:t>
          </w:r>
          <w:r>
            <w:rPr>
              <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
              <w:color w:val="64748B"/>
              <w:sz w:val="18"/>
            </w:rPr>
            <w:t> [{diff} · Bloom: {bloom} · Competency: {comp_str}]</w:t>
          </w:r>
        </w:p>
        <w:p>
          <w:pPr>
            <w:spacing w:after="120"/>
          </w:pPr>
          <w:r>
            <w:rPr>
              <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
              <w:b/>
              <w:color w:val="0F172A"/>
              <w:sz w:val="22"/>
            </w:rPr>
            <w:t>{stem}</w:t>
          </w:r>
        </w:p>
        """)

        # Options
        options = q.get("options") or []
        for oi, opt in enumerate(options):
            opt_letter = chr(65 + oi)
            opt_text = _escape_xml(opt)
            paragraphs.append(f"""
            <w:p>
              <w:pPr>
                <w:ind w:left="400"/>
                <w:spacing w:after="60"/>
              </w:pPr>
              <w:r>
                <w:rPr>
                  <w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/>
                  <w:b/>
                  <w:color w:val="475569"/>
                  <w:sz w:val="20"/>
                </w:rPr>
                <w:t>[   ]  {opt_letter}.  </w:t>
              </w:r>
              <w:r>
                <w:rPr>
                  <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
                  <w:sz w:val="21"/>
                  <w:color w:val="1E293B"/>
                </w:rPr>
                <w:t>{opt_text}</w:t>
              </w:r>
            </w:p>
            """)

    # If completed or requested with answer key: Answer Key Section
    if include_answers or result:
        paragraphs.append("""
        <w:p>
          <w:pPr>
            <w:pageBreakBefore/>
            <w:spacing w:before="240" w:after="120"/>
          </w:pPr>
          <w:r>
            <w:rPr>
              <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
              <w:b/>
              <w:color w:val="15803D"/>
              <w:sz w:val="32"/>
            </w:rPr>
            <w:t>Official Answer Key &amp; Grounded Explanations</w:t>
          </w:r>
        </w:p>
        <w:p>
          <w:pPr><w:spacing w:after="180"/></w:pPr>
          <w:r>
            <w:rPr><w:color w:val="64748B"/><w:sz w:val="20"/></w:rPr>
            <w:t>Verified against MoSPI statistical methodologies and training materials.</w:t>
          </w:r>
        </w:p>
        """)

        for idx, q in enumerate(questions, 1):
            stem = _escape_xml(q.get("stem") or "")
            ans_idx = q.get("answer_index")
            ans_text = _escape_xml(q.get("answer") or ((q.get("options") or [])[ans_idx] if ans_idx is not None and ans_idx < len(q.get("options") or []) else ""))
            ans_letter = chr(65 + ans_idx) if ans_idx is not None else ""
            expl = _escape_xml(q.get("explanation") or "")

            paragraphs.append(f"""
            <w:p>
              <w:pPr><w:spacing w:before="140" w:after="40"/></w:pPr>
              <w:r>
                <w:rPr><w:b/><w:color w:val="0F172A"/><w:sz w:val="22"/></w:rPr>
                <w:t>Q{idx}: {stem}</w:t>
              </w:r>
            </w:p>
            <w:p>
              <w:pPr><w:ind w:left="300"/><w:spacing w:after="40"/></w:pPr>
              <w:r>
                <w:rPr><w:b/><w:color w:val="15803D"/><w:sz w:val="20"/></w:rPr>
                <w:t>Correct Answer: Option {ans_letter} ({ans_text})</w:t>
              </w:r>
            </w:p>
            <w:p>
              <w:pPr><w:ind w:left="300"/><w:spacing w:after="120"/></w:pPr>
              <w:r>
                <w:rPr><w:color w:val="475569"/><w:sz w:val="19"/><w:i/></w:rPr>
                <w:t>Explanation: {expl}</w:t>
              </w:r>
            </w:p>
            """)

    # Footer signature block
    paragraphs.append("""
    <w:p>
      <w:pPr><w:spacing w:before="360" w:after="80"/></w:pPr>
      <w:r><w:rPr><w:sz w:val="18"/><w:color w:val="94A3B8"/></w:rPr>
        <w:t>_____________________________________________               _____________________________________________</w:t>
      </w:r>
    </w:p>
    <w:p>
      <w:pPr><w:spacing w:after="160"/></w:pPr>
      <w:r><w:rPr><w:b/><w:sz w:val="18"/><w:color w:val="475569"/></w:rPr>
        <w:t>Candidate Signature                                                 Authorized Training Evaluator (NSSTA / MoSPI)</w:t>
      </w:r>
    </w:p>
    """)

    # Build the full OpenXML document
    body_content = "\n".join(paragraphs)
    doc_xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    {body_content}
    <w:sectPr>
      <w:pgSz w:w="11906" w:h="16838"/>
      <w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="720" w:footer="720" w:gutter="0"/>
    </w:sectPr>
  </w:body>
</w:document>"""

    content_types = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
</Types>"""

    rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types)
        z.writestr("_rels/.rels", rels)
        z.writestr("word/document.xml", doc_xml.encode("utf-8"))

    return buf.getvalue()
