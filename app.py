import streamlit as st
import random

st.title("AI Brand Tweet Generator")

st.write("Generate 10 on-brand tweets based on brand details.")

# Input Layer
brand = st.text_input("Brand Name")
industry = st.text_input("Industry / Category")
objective = st.selectbox(
    "Campaign Objective",
    ["Engagement", "Promotion", "Awareness"]
)
product = st.text_area("Describe the brand's product or service")

if st.button("Generate Tweets"):

    # Simple Brand Voice Logic
    tone_options = ["witty", "premium", "informative", "bold", "friendly"]
    audience_options = ["young professionals", "tech enthusiasts", "daily consumers", "business owners"]

    tone = random.choice(tone_options)
    audience = random.choice(audience_options)

    st.subheader("Brand Voice Summary")

    st.write(f"- Brand Tone: {tone}")
    st.write(f"- Target Audience: {audience}")
    st.write(f"- Industry Focus: {industry}")
    st.write(f"- Campaign Goal: {objective}")

    # Tweet Templates
    tweet_templates = [
        f"{brand} is redefining {industry}. Experience innovation like never before.",
        f"Looking for the best in {industry}? {brand} has you covered.",
        f"{brand} is here to make {product} better for everyone.",
        f"Big things happening at {brand}! Stay tuned for more.",
        f"Why choose ordinary when {brand} offers extraordinary {product}?",
        f"The future of {industry} starts with {brand}.",
        f"Discover smarter solutions with {brand}.",
        f"{brand} believes in delivering quality and innovation every day.",
        f"Upgrade your experience with {brand}'s latest {product}.",
        f"Your journey with better {industry} solutions begins with {brand}."
    ]

    st.subheader("Generated Tweets")

    for i, tweet in enumerate(tweet_templates, 1):
        st.write(f"{i}. {tweet}")