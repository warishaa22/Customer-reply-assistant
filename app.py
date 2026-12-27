import os
import streamlit as st
from crewai import Agent, Task, Crew, LLM

st.title("Customer Reply Assistant")

menu = st.text_area("Shop info (items, prices, timings, delivery)", height=200)
message = st.text_area("Customer message")

if st.button("Write reply"):
    if not menu or not message:
        st.warning("Please fill both boxes.")
        st.stop()

    os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
    llm = LLM(model="groq/openai/gpt-oss-120b", temperature=0.2)

    reader = Agent(role="Message Reader", goal="Understand what the customer wants",
                   backstory="You read messages sent to a small shop.", llm=llm)
    writer = Agent(role="Reply Writer", goal="Write a short, polite reply",
                   backstory="You answer customers using only the shop info.", llm=llm)
    checker = Agent(role="Checker", goal="Remove wrong or made up details",
                    backstory="You compare replies with the shop info.", llm=llm)

    read_task = Task(
        description="List what the customer is asking: {message}",
        expected_output="A short list of questions", agent=reader)
    write_task = Task(
        description="Write a reply in the same language as this message: {message}\n"
                    "Use only this shop info: {menu}\n"
                    "If something is not there, say the owner will confirm it.",
        expected_output="A short reply", agent=writer)
    check_task = Task(
        description="Check every price and detail in the reply against this shop info: {menu}\n"
                    "Fix mistakes. Return only the final reply.",
        expected_output="The final reply only", agent=checker)

    crew = Crew(agents=[reader, writer, checker],
                tasks=[read_task, write_task, check_task])

    try:
        with st.spinner("Writing..."):
            result = crew.kickoff(inputs={"menu": menu, "message": message})
        st.subheader("Draft reply (check before sending)")
        st.code(result.raw, language=None, wrap_lines=True)
    except Exception as e:
        st.error(f"Something went wrong: {e}")
