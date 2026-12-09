import streamlit as st
import io, contextlib, traceback
from lessons import LESSONS
from museum import ERRORS

st.set_page_config(page_title="CodeDost", page_icon="🧑‍💻", layout="wide")

# ---------- STATE ----------
if "done" not in st.session_state:
    st.session_state.done = set()
if "lesson_idx" not in st.session_state:
    st.session_state.lesson_idx = 0
if "quiz_feedback" not in st.session_state:
    st.session_state.quiz_feedback = {}

# ---------- SIDEBAR ----------
with st.sidebar:
    st.title("🧑‍💻 CodeDost")
    st.caption("Python seekho, bina bore hue!")
    st.divider()

    mode = st.radio("Kahan jaana hai?", ["📖 Lessons", "🏛️ Galti Museum"], index=0)
    st.divider()

    if mode == "📖 Lessons":
        st.subheader("Lessons List")
        for i, l in enumerate(LESSONS):
            tick = "✅" if l["id"] in st.session_state.done else "⬜"
            if st.button(f"{tick} {l['title']}", key=f"nav_{l['id']}", use_container_width=True):
                st.session_state.lesson_idx = i
                st.rerun()

        st.divider()
        progress = len(st.session_state.done) / len(LESSONS)
        st.progress(progress, text=f"Progress: {len(st.session_state.done)}/{len(LESSONS)}")
        if progress == 1.0:
            st.success("Sab lessons complete! 🏆 Pro level coder!")

# ---------- VIEW 1: LESSONS ----------
if mode == "📖 Lessons":
    lesson = LESSONS[st.session_state.lesson_idx]

    st.title(lesson["title"])
    st.info(lesson["intro"])

    left, right = st.columns([1, 1])

    # Left: Code & Line-by-Line
    with left:
        st.subheader("📖 Line-by-Line Explanation")
        st.code(lesson["code"], language="python")

        st.caption("Neeche kisi bhi line pe click karke funny explanation padho 👇")
        for line, explain in lesson["lines"]:
            if not line.strip():
                continue
            with st.expander(f"`{line.strip()}`"):
                st.markdown(explain)

    # Right: Live Playground
    with right:
        st.subheader("🎮 Live Playground")
        st.caption(f"💡 Challenge: {lesson['try_this']}")

        user_code = st.text_area(
            "Code edit karo aur Run dabao:",
            value=lesson["code"],
            height=200,
            key=f"editor_{lesson['id']}",
        )

        if st.button("▶️ Run Code", type="primary", use_container_width=True):
            buffer = io.StringIO()
            try:
                with contextlib.redirect_stdout(buffer):
                    exec(user_code, {"__builtins__": __builtins__}, {})
                output = buffer.getvalue()
                st.markdown("**Output:**")
                st.code(output if output.strip() else "(kuch print nahi hua)", language="text")
                st.success("Mast chala! 🎉")
            except Exception:
                st.markdown("**Error aaya — panic mat karo, normal hai 😄**")
                st.code(traceback.format_exc(limit=1), language="text")
                st.info("💡 Tip: Galti Museum tab khol ke dekho ye error kyu aaya!")

    st.divider()

    # ---------- QUIZ SECTION ----------
    st.subheader("🧠 Chhota sa Quiz (Check karo kitna samjha)")
    quiz = lesson["quiz"]
    st.write(f"**Sawaal:** {quiz['question']}")

    quiz_key = f"quiz_{lesson['id']}"
    selected = st.radio("Option chuno:", quiz["options"], key=quiz_key)

    if st.button("Submit Answer", key=f"btn_{lesson['id']}"):
        choice_idx = quiz["options"].index(selected)
        if choice_idx == quiz["correct"]:
            st.session_state.quiz_feedback[lesson['id']] = ("success", f"Bilkul Sahi! 🎯 {quiz['explanation']}")
            st.session_state.done.add(lesson["id"])
            st.balloons()
        else:
            st.session_state.quiz_feedback[lesson['id']] = ("error", f"Galat jawab re! 😅 Dobara socho. Tip: {quiz['explanation']}")

    if lesson['id'] in st.session_state.quiz_feedback:
        status, msg = st.session_state.quiz_feedback[lesson['id']]
        if status == "success":
            st.success(msg)
        else:
            st.error(msg)

    st.divider()

    # Footer navigation
    c1, c2, c3 = st.columns([1, 1, 1])
    with c1:
        if st.session_state.lesson_idx > 0:
            if st.button("⬅️ Pichla lesson", use_container_width=True):
                st.session_state.lesson_idx -= 1
                st.rerun()
    with c2:
        pass
    with c3:
        if st.session_state.lesson_idx < len(LESSONS) - 1:
            if st.button("Agla lesson ➡️", use_container_width=True):
                st.session_state.lesson_idx += 1
                st.rerun()

# ---------- VIEW 2: GALTI MUSEUM ----------
else:
    st.title("🏛️ Galti Museum")
    st.markdown("Beginner ho toh ye errors aane hi aane hain. Daro mat — inka asli matlab samjho!")
    st.divider()

    for err in ERRORS:
        with st.expander(f"🔴 `{err['name']}` — {err['tagline']}"):
            st.markdown(f"**Kyu aata hai?** {err['desc']}")
            
            c_bad, c_fix = st.columns(2)
            with c_bad:
                st.markdown("**❌ Ye galti mat karna:**")
                st.code(err['bad_code'], language="python")
            with c_fix:
                st.markdown("**✅ Aise theek karo:**")
                st.code(err['fix_code'], language="python")
            
            st.info(f"💡 **Desi Gyaan:** {err['gyaan']}")