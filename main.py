import streamlit as st
import random

st.set_page_config(page_title="HTML Quiz", page_icon="📝")
st.title("📝 HTML Quiz Application")

# ------------------------------
# Questions list
# ------------------------------
questions = [
  {
    "question": "What does HTML stand for?",
    "options": ["Hyperlinks and Text Markup Language", "Hyper Text Markup Language", "Home Tool Markup Language", "Hyper Tool Multi Language"],
    "answer": "Hyper Text Markup Language"
  },
  {
    "question": "Which HTML element is used to define the title of a document?",
    "options": ["<head>", "<title>", "<meta>", "<h1>"],
    "answer": "<title>"
  },
  {
    "question": "Which tag is used to create a hyperlink in HTML?",
    "options": ["<link>", "<a>", "<href>", "<hyper>"],
    "answer": "<a>"
  },
  {
    "question": "What is the correct HTML element for inserting a line break?",
    "options": ["<lb>", "<br>", "<break>", "<hr>"],
    "answer": "<br>"
  },
  {
    "question": "Which tag is used for the largest heading in HTML?",
    "options": ["<head>", "<h6>", "<h1>", "<header>"],
    "answer": "<h1>"
  },
  {
    "question": "Which HTML element is used to display an image?",
    "options": ["<image>", "<img>", "<src>", "<pic>"],
    "answer": "<img>"
  },
  {
    "question": "Which attribute is used to define inline CSS styles?",
    "options": ["class", "style", "css", "inline"],
    "answer": "style"
  },
  {
    "question": "Which HTML tag is used to create an ordered list?",
    "options": ["<ol>", "<ul>", "<list>", "<order>"],
    "answer": "<ol>"
  },
  {
    "question": "Which attribute is used to provide alternative text for an image?",
    "options": ["alt", "title", "src", "name"],
    "answer": "alt"
  },
  {
    "question": "Which tag is used to add a row in an HTML table?",
    "options": ["<td>", "<tr>", "<th>", "<row>"],
    "answer": "<tr>"
  },
  {
    "question": "Which HTML tag is used for a horizontal line?",
    "options": ["<line>", "<hr>", "<break>", "<hline>"],
    "answer": "<hr>"
  },
  {
    "question": "Which tag defines a paragraph in HTML?",
    "options": ["<para>", "<pg>", "<p>", "<text>"],
    "answer": "<p>"
  },
  {
    "question": "Which tag is used for an unordered list?",
    "options": ["<list>", "<ul>", "<ol>", "<unordered>"],
    "answer": "<ul>"
  },
  {
    "question": "Which HTML tag is used to define emphasized text?",
    "options": ["<em>", "<i>", "<b>", "<strong>"],
    "answer": "<em>"
  },
  {
    "question": "Which HTML tag is used for bold text?",
    "options": ["<bold>", "<b>", "<strong>", "<text-bold>"],
    "answer": "<b>"
  },
  {
    "question": "What is the correct HTML element for inserting a background image?",
    "options": ["<background>", "<body background='...'>", "<img background>", "<bg>"],
    "answer": "<body background='...'>"
  },
  {
    "question": "Which HTML tag is used to play video files?",
    "options": ["<movie>", "<video>", "<media>", "<play>"],
    "answer": "<video>"
  },
  {
    "question": "Which HTML tag is used to create a dropdown list?",
    "options": ["<dropdown>", "<input type='list'>", "<select>", "<option>"],
    "answer": "<select>"
  },
  {
    "question": "Which tag is used to make a checkbox in HTML?",
    "options": ["<box>", "<input type='checkbox'>", "<check>", "<cb>"],
    "answer": "<input type='checkbox'>"
  },
  {
    "question": "Which HTML tag is used to insert audio?",
    "options": ["<sound>", "<audio>", "<music>", "<media>"],
    "answer": "<audio>"
  },

  {
    "question": "Which tag is used to create a form in HTML?",
    "options": ["<form>", "<input>", "<fieldset>", "<data>"],
    "answer": "<form>"
  },
  {
    "question": "Which input type is used to select only one option?",
    "options": ["checkbox", "select", "radio", "button"],
    "answer": "radio"
  },
  {
    "question": "Which attribute specifies the URL of an image?",
    "options": ["href", "src", "link", "url"],
    "answer": "src"
  },
  {
    "question": "What is the default method for form submission?",
    "options": ["GET", "POST", "PUT", "DELETE"],
    "answer": "GET"
  },
  {
    "question": "Which HTML tag is used to define metadata?",
    "options": ["<meta>", "<head>", "<title>", "<data>"],
    "answer": "<meta>"
  },
  {
    "question": "Which tag is used to group table headers?",
    "options": ["<thead>", "<th>", "<header>", "<hgroup>"],
    "answer": "<thead>"
  },
  {
    "question": "Which tag is used to merge table columns?",
    "options": ["colspan", "rowspan", "merge", "combine"],
    "answer": "colspan"
  },
  {
    "question": "Which HTML element is used for inline frames?",
    "options": ["<frame>", "<iframe>", "<window>", "<embed>"],
    "answer": "<iframe>"
  },
  {
    "question": "Which attribute specifies that an input field must be filled out?",
    "options": ["required", "mandatory", "validate", "check"],
    "answer": "required"
  },
  {
    "question": "Which HTML element is used to embed JavaScript?",
    "options": ["<js>", "<javascript>", "<script>", "<code>"],
    "answer": "<script>"
  },
  {
    "question": "Which attribute is used to uniquely identify an element?",
    "options": ["id", "class", "name", "key"],
    "answer": "id"
  },
  {
    "question": "Which attribute is used to group multiple checkboxes?",
    "options": ["name", "id", "group", "set"],
    "answer": "name"
  },
  {
    "question": "Which tag is used to embed external content?",
    "options": ["<embed>", "<object>", "<iframe>", "All of the above"],
    "answer": "All of the above"
  },
  {
    "question": "Which tag is used for scalable vector graphics?",
    "options": ["<svg>", "<canvas>", "<vector>", "<path>"],
    "answer": "<svg>"
  },
  {
    "question": "Which tag is used to define client-side image maps?",
    "options": ["<map>", "<area>", "<canvas>", "<figure>"],
    "answer": "<map>"
  },

  {
    "question": "Which new semantic element was introduced in HTML5?",
    "options": ["<section>", "<div>", "<font>", "<blink>"],
    "answer": "<section>"
  },
  {
    "question": "Which HTML5 element is used for navigation links?",
    "options": ["<nav>", "<menu>", "<ul>", "<links>"],
    "answer": "<nav>"
  },
  {
    "question": "Which HTML5 element is used for drawing graphics?",
    "options": ["<svg>", "<canvas>", "<graphics>", "<draw>"],
    "answer": "<canvas>"
  },
  {
    "question": "Which API allows storage of data in the browser?",
    "options": ["WebSQL", "LocalStorage", "Cookies", "IndexedDB"],
    "answer": "LocalStorage"
  },
  {
    "question": "Which attribute specifies the character encoding for an HTML document?",
    "options": ["charset", "encoding", "lang", "meta"],
    "answer": "charset"
  },
  {
    "question": "Which tag defines the footer of a document?",
    "options": ["<footer>", "<bottom>", "<end>", "<section>"],
    "answer": "<footer>"
  },
  {
    "question": "Which HTML tag is used to define an article?",
    "options": ["<article>", "<post>", "<section>", "<blog>"],
    "answer": "<article>"
  },
  {
    "question": "Which HTML tag defines highlighted text?",
    "options": ["<highlight>", "<mark>", "<strong>", "<em>"],
    "answer": "<mark>"
  },
  {
    "question": "Which HTML tag specifies the main content of a document?",
    "options": ["<main>", "<body>", "<section>", "<article>"],
    "answer": "<main>"
  },
  {
    "question": "Which HTML5 tag defines a figure with a caption?",
    "options": ["<figure>", "<figcaption>", "Both", "None"],
    "answer": "Both"
  },
  {
    "question": "Which element is used for progress bars in HTML5?",
    "options": ["<loading>", "<progress>", "<meter>", "<bar>"],
    "answer": "<progress>"
  },
  {
    "question": "Which element is used to represent scalar measurement?",
    "options": ["<progress>", "<meter>", "<scale>", "<value>"],
    "answer": "<meter>"
  },
  {
    "question": "Which HTML feature allows video playback without plugins?",
    "options": ["<video>", "<embed>", "<media>", "<movie>"],
    "answer": "<video>"
  },
  {
    "question": "Which element represents self-contained content?",
    "options": ["<section>", "<article>", "<aside>", "<main>"],
    "answer": "<article>"
  },
  {
    "question": "Which HTML API allows geolocation?",
    "options": ["navigator.geolocation", "geoAPI", "locationAPI", "mapAPI"],
    "answer": "navigator.geolocation"
  }
]



# ------------------------------
# Session states
# ------------------------------
if "questions" not in st.session_state:
    st.session_state.questions = random.sample(questions, len(questions))  # shuffle questions

if "current_index" not in st.session_state:
    st.session_state.current_index = 0

if "score" not in st.session_state:
    st.session_state.score = 0

# ------------------------------
# End Condition
# ------------------------------
if st.session_state.current_index >= len(st.session_state.questions) or st.session_state.current_index >= 50:
    st.success("🎉 Quiz Finished! ✅")
    st.write(f"✅ Correct Answers: {st.session_state.score}")
    st.write(f"❌ Wrong Answers: {st.session_state.current_index - st.session_state.score}")
    st.write(f"🎯 Total Attempted: {st.session_state.current_index}")
    st.stop()

# ------------------------------
# Current Question
# ------------------------------
question = st.session_state.questions[st.session_state.current_index]

st.subheader(f"Q{st.session_state.current_index+1}: {question['question']}")
selected_option = st.radio("Choose an option:", question["options"], key=f"q_{st.session_state.current_index}")

# ------------------------------
# Submit Answer
# ------------------------------
if st.button("Submit Answer"):
    if selected_option == question["answer"]:
        st.success("✅ Correct! 🎉")
        st.session_state.score += 1
    else:
        st.error(f"❌ Wrong! The correct answer is {question['answer']}.")

    st.session_state.current_index += 1
    st.rerun()
