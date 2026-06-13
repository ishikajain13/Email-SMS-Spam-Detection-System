import streamlit as st
import pickle
import string
from nltk.corpus import stopwords
import nltk
from nltk.stem.porter import PorterStemmer

ps = PorterStemmer()


def transform_text(text):
    text = text.lower()
    text = nltk.word_tokenize(text)

    y = []
    for i in text:
        if i.isalnum():
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        if i not in stopwords.words('english') and i not in string.punctuation:
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        y.append(ps.stem(i))

    return " ".join(y)

tfidf = pickle.load(open('vectorizer.pkl','rb'))
model = pickle.load(open('model.pkl','rb'))

st.title("📧 Smart Spam Detection System")
st.markdown("Detect whether an Email or SMS message is **Spam** or **Not Spam** using Machine Learning.")

input_sms = st.text_area(
    "✍️ Enter your Email or SMS message below",
    height=180
)
if input_sms:
    st.write(f"**Characters:** {len(input_sms)}")
    st.write(f"**Words:** {len(input_sms.split())}")

if st.button("🔍 Analyze Message"):
    # 1. preprocess
    transformed_sms = transform_text(input_sms)
    # 2. vectorize
    vector_input = tfidf.transform([transformed_sms])
    # 3. predict
    result = model.predict(vector_input)[0]

    # 4. Display
    if result == 1:
        st.error("🚨 Spam Message Detected")
    else:
        st.success("✅ Legitimate Message (Not Spam)")
