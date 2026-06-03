import streamlit as st
import fitz

st.set_page_config(page_title="BioPaper AI")

st.title("🧬 BioPaper AI")

uploaded_file = st.file_uploader(
    "Upload a Research Paper",
    type="pdf"
)

if uploaded_file:

    pdf = fitz.open(
        stream=uploaded_file.read(),
        filetype="pdf"
    )

    text = ""

    for page in pdf:
        text += page.get_text()

    st.success("PDF uploaded successfully!")

    st.write("📄 Pages:", len(pdf))
    st.write("📝 Total characters extracted:", len(text))

    # Paper title
    st.subheader("Paper Title")
    title = text.split("\n")[0]
    st.write(title)

    # Full text
    st.subheader("Extracted Text")

    st.text_area(
        "Research Paper Content",
        text,
        height=400
    )

    # Summary Section
    st.subheader("Summary")

    if st.button("Generate Summary"):

        words = text.split()

        short_summary = " ".join(words[:200])

        st.write(short_summary)

        st.download_button(
            "Download Summary",
            short_summary,
            file_name="summary.txt"
        )

    # Search Section
    st.subheader("Search in Paper")

    search_term = st.text_input("Enter keyword")

    if search_term:

        matches = []
        start = 0

        while True:

            pos = text.lower().find(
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

                snippet = text[
                    max(0, pos - 100):
                    min(len(text), pos + 300)
                ]

                st.write(snippet)
                st.write("---")

    # Q&A Section
    st.subheader("Ask About the Paper")

    question = st.text_input(
        "Ask a question about the paper"
    )

    if question:

        if "title" in question.lower():
            st.write("Paper Title:")
            st.write(title)

        elif "page" in question.lower():
            st.write(f"This paper has {len(pdf)} pages.")

        elif "summary" in question.lower():
            words = text.split()
            st.write(" ".join(words[:200]))

        else:
            st.info(
                "AI Q&A not connected yet. This will be the next feature."
            )