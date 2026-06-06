import streamlit as st
import random

if "wardrobe" not in st.session_state:
    st.session_state.wardrobe = []

streetwear_items = {
    "tops": [
        "Oversized Hoodie",
        "Graphic Tee",
        "Bomber Jacket"
    ],

    "bottoms": [
        "Cargo Pants",
        "Baggy Jeans",
        "Joggers"
    ],

    "shoes": [
        "Chunky Sneakers",
        "High Tops",
        "Skate Shoes"
    ],

    "accessories": [
        "Crossbody Bag",
        "Silver Chain",
        "Beanie"
    ]
}

dark_academia_items = [
    "Black Turtleneck",
    "Brown Trench Coat",
    "Pleated Trousers",
    "Leather Boots",
    "Vintage Scarf"
]

minimal_items = [
    "White Shirt",
    "Beige Trousers",
    "Clean Sneakers",
    "Silver Accessories",
    "Neutral Blazer"
]

y2k_items = [
    "Baby Tee",
    "Baggy Jeans",
    "Platform Sneakers",
    "Tinted Glasses",
    "Butterfly Clips"
]

femme_fatale_items = [
    "Cocktail Dress",
    "Leather Jacket",
    "Statement Heels",
    "Sharp Jewellery",
    "Bold Red Lipstick"
]

boho_chic_items = [
    "Maxi Dress",
    "Suede Jacket",
    "Textured Bag",
    "Crystal Jewellery",
    "Wide Brim Hat"
]

casual_items = [
    "Relaxed Fit T-Shirt",
    "Denim Jeans",
    "Converse Shoes",
    "Simple Watch",
    "Canvas Tote Bag"
]

st.set_page_config(
    page_title="AI Outfit Engine",
    page_icon="assets/icon.png",
    layout="centered"
)
# PAGE TITLE
st.title("AI Outfit Recommendation Engine")

st.subheader("Your personal AI stylist.")

# USER INPUTS

uploaded_file = st.file_uploader(
    "Upload your outfit inspiration",
    type=["jpg", "png", "jpeg"]
)

if uploaded_file:
    st.image(uploaded_file, width=300)
    
mood = st.selectbox(
    "Choose your aesthetic:",
    ["Streetwear", "Dark Academia", "Minimal", "Y2K", "Casual","Boho Chic", "Femme Fatale"]
)

weather = st.selectbox(
    "What's the weather?",
    ["Sunny", "Rainy", "Cold", "Cloudy"]
)

occasion = st.selectbox(
    "What's the occasion?",
    ["College", "Cafe Date", "Party", "Casual Hangout"]
)
st.write("## Add Items To Your Wardrobe")
new_item = st.text_input(
    "Add a clothing item"
)
if st.button("Add To Wardrobe"):

    if new_item:
        st.session_state.wardrobe.append(new_item)

        st.success(f"{new_item} added to wardrobe!")
        st.write("## Your Wardrobe")

for item in st.session_state.wardrobe:
    st.write(f"- {item}")
# RECOMMENDATION BUTTON
if st.button("Generate Outfit"):

    # CREATE EMPTY LIST
    all_items = []

    # ADD USER WARDROBE ITEMS
    all_items.extend(st.session_state.wardrobe)

    # ADD AESTHETIC ITEMS
    if mood == "Streetwear":
        top = random.choice(streetwear_items["tops"])
        bottom = random.choice(streetwear_items["bottoms"])
        shoes = random.choice(streetwear_items["shoes"])
        accessory = random.choice(streetwear_items["accessories"])
        st.success("Outfit Generated Successfully!")

        st.write("## Structured Streetwear Outfit")

        st.write(f"Top: {top}")
        st.write(f"Bottom: {bottom}")
        st.write(f"Shoes: {shoes}")
        st.write(f"Accessory: {accessory}")

    elif mood == "Dark Academia":
        all_items.extend(dark_academia_items)

    elif mood == "Minimal":
        all_items.extend(minimal_items)

    elif mood == "Y2K":
        all_items.extend(y2k_items)

    elif mood == "Femme Fatale":
        all_items.extend(femme_fatale_items)

    elif mood == "Boho Chic":
        all_items.extend(boho_chic_items)

    else:
        all_items.extend(casual_items)

    # REMOVE DUPLICATES
    all_items = list(set(all_items))

    # GENERATE FINAL OUTFIT
    # final_outfit = random.sample(
        #all_items,
        #min(3, len(all_items))
    #)

    # DISPLAY RESULT
    #st.success("Outfit Generated Successfully!")

    #st.write("## AI Generated Outfit")

    #for item in final_outfit:
     #   st.write(f"- {item}")

    # DISPLAY RESULT
    #st.success("Outfit Generated Successfully!")
