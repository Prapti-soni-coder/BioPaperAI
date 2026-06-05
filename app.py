import streamlit as st
import fitz
import re

# --------------------------------------------------
# PAGE SETTINGS
# --------------------------------------------------

st.set_page_config(
    page_title="BioPaper AI",
    page_icon="🧬",
    layout="wide"
)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🧬 BioPaper AI")

st.markdown("""
### Biotechnology Research Paper Assistant

Upload a research paper and:

- 📄 Extract text
- 📋 Generate summaries
- 🔍 Search keywords
- 🔗 Extract links
- ❓ Ask questions (basic version)
""")

st.caption("BioPaper AI Beta v0.4")

# --------------------------------------------------
# FILE UPLOAD
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload a PDF Research Paper",
    type=["pdf"]
)

# --------------------------------------------------
# PROCESS PDF
# --------------------------------------------------

if uploaded_file is not None:

    pdf = fitz.open(
        stream=uploaded_file.read(),
        filetype="pdf"
    )

    text = ""

    for page in pdf:
        text += page.get_text()

    # Clean text

    clean_text = text.replace("￾", "")
    clean_text = clean_text.replace(". ", ".\n\n")

    st.success("PDF uploaded successfully!")

    # --------------------------------------------------
    # STATS
    # --------------------------------------------------

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Pages", len(pdf))

    with col2:
        st.metric("Characters Extracted", len(text))

    # --------------------------------------------------
    # TITLE EXTRACTION
    # --------------------------------------------------

    lines = text.split("\n")

    title = uploaded_file.name.replace(".pdf", "")

    for line in lines[:15]:

        line = line.strip()

        if (
            len(line) > 15
            and len(line) < 120
            and "department" not in line.lower()
            and "university" not in line.lower()
            and "doi" not in line.lower()
            and "available online" not in line.lower()
            and "current opinion" not in line.lower()
            and "@" not in line
        ):
            title = line
            break

    st.subheader("📑 Paper Title")
    st.success(title)

    # --------------------------------------------------
    # PAPER PREVIEW
    # --------------------------------------------------

    st.subheader("📖 Paper Preview")

    preview_words = clean_text.split()

    preview_text = " ".join(preview_words[:500])

    st.text_area(
        "Preview (First 500 Words)",
        preview_text,
        height=250
    )

    # --------------------------------------------------
    # FULL TEXT
    # --------------------------------------------------

    with st.expander("📄 View Full Extracted Text"):

        st.text_area(
            "Full Paper Text",
            clean_text,
            height=500
        )

    # --------------------------------------------------
    # SUMMARY
    # --------------------------------------------------

    st.subheader("📋 Summary")

    if st.button("Generate Summary"):

        words = clean_text.split()

        short_summary = " ".join(words[:250])

        st.write(short_summary)

        st.download_button(
            "⬇ Download Summary",
            short_summary,
            file_name="summary.txt"
        )
# --------------------------------------------------
# VIVA QUESTIONS
# --------------------------------------------------

st.subheader("🎓 Viva Questions")

if st.button("Generate Viva Questions"):

    questions = []

    questions.append("What is the main objective of this research?")
    questions.append("Which methodology was used in this study?")
    questions.append("What are the key findings?")
    questions.append("What are the limitations of the study?")
    questions.append("What future applications are suggested?")

    for i, q in enumerate(questions, start=1):
        st.write(f"{i}. {q}")
# --------------------------------------------------
# STUDY NOTES
# --------------------------------------------------

st.subheader("📝 Study Notes")

if st.button("Generate Study Notes"):

    notes = " ".join(clean_text.split()[:150])

    st.write(notes)

    # --------------------------------------------------
    # SEARCH
    # --------------------------------------------------

    st.subheader("🔍 Search in Paper")

    search_term = st.text_input(
        "Enter keyword"
    )

    if search_term:

        matches = []

        start = 0

        while True:

            pos = clean_text.lower().find(
                search_term.lower(),
                start
            )

            if pos == -1:
                break

            matches.append(pos)

            start = pos + 1

        if len(matches) == 0:

            st.error("Keyword not found")

        else:

            st.success(
                f"Found {len(matches)} match(es)"
            )

            for pos in matches[:5]:

                snippet = clean_text[
                    max(0, pos - 120):
                    min(len(clean_text), pos + 250)
                ]

                st.write(snippet)

                st.write("---")

    # --------------------------------------------------
    # LINKS
    # --------------------------------------------------

    urls = re.findall(
        r'https?://\S+',
        text
    )

    if urls:

        st.subheader("🔗 Links Found")

        for url in urls[:10]:

            st.markdown(
                f"- [{url}]({url})"
            )

    # --------------------------------------------------
    # BASIC Q&A
    # --------------------------------------------------

    st.subheader("❓ Ask About the Paper")

    question = st.text_input(
        "Ask a question"
    )

    if question:

        q = question.lower()

        if "title" in q:

            st.write(title)

        elif "page" in q:

            st.write(
                f"This paper contains {len(pdf)} pages."
            )

        elif "summary" in q:

            st.write(
                " ".join(
                    clean_text.split()[:250]
                )
            )

        else:

            st.info(
                "AI-powered answers coming soon."
            )

else:

    st.info(
        "Upload a PDF research paper to begin."
    )
