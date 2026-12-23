Python

import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

st.set_page_config(
    page_title="ConsumerCare AI | Help Center",
    page_icon="🛍️",
    layout="wide"
)

# ---------------- TRANSLATIONS ----------------

translations = {
    "English": {
        "tagline": "Your trusted customer support assistant",
        "choose_language": "🌐 Choose Language",
        "home": "🏠 Home",
        "help_center": "Help Center",
        "track": "Track Your Package",
        "shipping": "Shipping Speed & Charges",
        "returns": "Returns & Replacements",
        "return_status": "Return Status",
        "refund_status": "Refund Status",
        "cashback": "Cashback & Transactions",
        "orders": "Orders & Payments",
        "more_help": "More Help",
        "hero": "How can we help you today?",
        "hero_text": "Orders, deliveries, returns and refunds — all in one place.",
        "search_help": "🔎 Search Help",
        "search_label": "What do you need help with?",
        "search_placeholder": "Track my order, check refund, return a product...",
        "search_button": "Search Help",
        "explore": "📦 Explore Help Topics",
        "assistance": "💙 Need more assistance?",
        "assistance_text": "Ask ConsumerCare AI your consumer-related questions.",
        "track_title": "🚚 Track Your Package",
        "track_text": "Enter your demo order ID to view shipping details.",
        "order_id": "Order ID",
        "track_button": "Track Order",
        "order_found": "Demo order found!",
        "price": "Price",
        "shipping_label": "Shipping",
        "status": "Status",
        "delivery": "Delivery",
        "sample_tracking": "This is sample tracking data for the project demo.",
        "order_not_found": "Demo order not found. Try CC1001, CC1002 or CC1003.",
        "shipping_title": "⚡ Shipping Speed & Charges",
        "standard": "🚚 Standard Delivery",
        "standard_days": "Estimated delivery: 3–5 business days",
        "standard_charge": "Demo shipping charge: ₹40",
        "express": "⚡ Express Delivery",
        "express_days": "Estimated delivery: 1–2 business days",
        "express_charge": "Demo shipping charge: ₹100",
        "free_shipping": "🎁 Free Shipping",
        "free_shipping_text": "Demo orders above ₹999 qualify for free shipping.",
        "demo_policy": "These are illustrative demo policies, not actual company charges.",
        "returns_title": "↩️ Returns & Replacements",
        "select_order": "Select your demo order",
        "product": "Product",
        "reason": "Reason for Return or Replacement",
        "defective": "Defective Product",
        "wrong_item": "Wrong Item Received",
        "damaged": "Product Damaged",
        "unexpected": "Product Not as Expected",
        "other": "Other",
        "what_would_you_like": "What would you like?",
        "return_refund": "Return & Refund",
        "replacement": "Replacement",
        "submit_request": "Submit Request",
        "request_success": "Demo request submitted successfully!",
        "request_demo": "This demo does not submit a real company return request.",
        "check_return_title": "📋 Check Return Status",
        "check_return": "Check Return",
        "return_label": "Return Status",
        "check_refund_title": "💰 Check Refund Status",
        "check_refund": "Check Refund",
        "refund_label": "Refund Status",
        "refund_timing": "Refund timing depends on the seller and payment method.",
        "cashback_title": "🎁 Cashback & Transactions",
        "balance": "💰 Demo Cashback Balance",
        "reward_text": "Sample reward balance for project demonstration.",
        "transaction": "💳 Demo Transaction",
        "transaction_id": "Transaction ID",
        "amount": "Amount",
        "successful": "Successful",
        "demo_transaction": "Demo transaction information only.",
        "orders_title": "🛒 Orders & Payments",
        "order_info": "Select an order to view sample order information.",
        "demo_order": "Demo Order ID",
        "payment_info": "For real payment issues, contact the actual seller or payment provider.",
        "more_title": "❓ More Help",
        "ask_text": "Ask ConsumerCare AI for consumer support guidance.",
        "your_question": "Your Question",
        "question_placeholder": "Describe your problem here...",
        "ask_ai": "✨ Ask ConsumerCare AI",
        "ai_answer": "💙 ConsumerCare AI Answer",
        "ai_loading": "AI is preparing your answer...",
        "enter_question": "Please enter your question.",
        "footer": "ConsumerCare AI | Smart Support • Simple Solutions",
        "powered": "Powered by Generative AI | Hackathon Demo",
        "language_instruction": "Answer in simple English."
    },

    "Hindi": {
        "tagline": "आपका भरोसेमंद ग्राहक सहायता सहायक",
        "choose_language": "🌐 भाषा चुनें",
        "home": "🏠 होम",
        "help_center": "सहायता केंद्र",
        "track": "अपने पैकेज को ट्रैक करें",
        "shipping": "डिलीवरी समय और शुल्क",
        "returns": "वापसी और प्रतिस्थापन",
        "return_status": "वापसी की स्थिति",
        "refund_status": "रिफंड की स्थिति",
        "cashback": "कैशबैक और लेन-देन",
        "orders": "ऑर्डर और भुगतान",
        "more_help": "अधिक सहायता",
        "hero": "आज हम आपकी कैसे मदद कर सकते हैं?",
        "hero_text": "ऑर्डर, डिलीवरी, वापसी और रिफंड — सब एक जगह।",
        "search_help": "🔎 सहायता खोजें",
        "search_label": "आपको किस चीज़ में मदद चाहिए?",
        "search_placeholder": "मेरा ऑर्डर ट्रैक करें, रिफंड देखें...",
        "search_button": "सहायता खोजें",
        "explore": "📦 सहायता विषय देखें",
        "assistance": "💙 क्या आपको और सहायता चाहिए?",
        "assistance_text": "अपने उपभोक्ता संबंधी प्रश्न ConsumerCare AI से पूछें।",
        "track_title": "🚚 अपने पैकेज को ट्रैक करें",
        "track_text": "डिलीवरी जानकारी देखने के लिए अपना डेमो ऑर्डर ID दर्ज करें।",
        "order_id": "ऑर्डर ID",
        "track_button": "ऑर्डर ट्रैक करें",
        "order_found": "डेमो ऑर्डर मिल गया!",
        "price": "कीमत",
        "shipping_label": "डिलीवरी",
        "status": "स्थिति",
        "delivery": "डिलीवरी तारीख",
        "sample_tracking": "यह प्रोजेक्ट डेमो के लिए नमूना ट्रैकिंग डेटा है।",
        "order_not_found": "ऑर्डर नहीं मिला। CC1001, CC1002 या CC1003 आज़माएं।",
        "shipping_title": "⚡ डिलीवरी समय और शुल्क",
        "standard": "🚚 सामान्य डिलीवरी",
        "standard_days": "अनुमानित समय: 3–5 कार्य दिवस",
        "standard_charge": "डेमो डिलीवरी शुल्क: ₹40",
        "express": "⚡ एक्सप्रेस डिलीवरी",
        "express_days": "अनुमानित समय: 1–2 कार्य दिवस",
        "express_charge": "डेमो डिलीवरी शुल्क: ₹100",
        "free_shipping": "🎁 मुफ्त डिलीवरी",
        "free_shipping_text": "₹999 से अधिक के डेमो ऑर्डर पर मुफ्त डिलीवरी।",
        "demo_policy": "ये केवल डेमो नीतियां हैं, वास्तविक कंपनी शुल्क नहीं।",
        "returns_title": "↩️ वापसी और प्रतिस्थापन",
        "select_order": "अपना डेमो ऑर्डर चुनें",
        "product": "उत्पाद",
        "reason": "वापसी या प्रतिस्थापन का कारण",
        "defective": "खराब उत्पाद",
        "wrong_item": "गलत वस्तु प्राप्त हुई",
        "damaged": "उत्पाद क्षतिग्रस्त है",
        "unexpected": "उत्पाद उम्मीद के अनुसार नहीं है",
        "other": "अन्य",
        "what_would_you_like": "आप क्या चाहते हैं?",
        "return_refund": "वापसी और रिफंड",
        "replacement": "प्रतिस्थापन",
        "submit_request": "अनुरोध भेजें",
        "request_success": "डेमो अनुरोध सफलतापूर्वक भेजा गया!",
        "request_demo": "यह डेमो वास्तविक कंपनी में अनुरोध नहीं भेजता।",
        "check_return_title": "📋 वापसी की स्थिति देखें",
        "check_return": "वापसी जांचें",
        "return_label": "वापसी की स्थिति",
        "check_refund_title": "💰 रिफंड की स्थिति देखें",
        "check_refund": "रिफंड जांचें",
        "refund_label": "रिफंड की स्थिति",
        "refund_timing": "रिफंड का समय विक्रेता और भुगतान विधि पर निर्भर करता है।",
        "cashback_title": "🎁 कैशबैक और लेन-देन",
        "balance": "💰 डेमो कैशबैक बैलेंस",
        "reward_text": "प्रोजेक्ट डेमो के लिए नमूना रिवॉर्ड बैलेंस।",
        "transaction": "💳 डेमो लेन-देन",
        "transaction_id": "लेन-देन ID",
        "amount": "राशि",
        "successful": "सफल",
        "demo_transaction": "केवल डेमो लेन-देन जानकारी।",
        "orders_title": "🛒 ऑर्डर और भुगतान",
        "order_info": "ऑर्डर की जानकारी देखने के लिए ऑर्डर चुनें।",
        "demo_order": "डेमो ऑर्डर ID",
        "payment_info": "वास्तविक भुगतान समस्या के लिए विक्रेता या भुगतान प्रदाता से संपर्क करें।",
        "more_title": "❓ अधिक सहायता",
        "ask_text": "उपभोक्ता सहायता के लिए ConsumerCare AI से पूछें।",
        "your_question": "आपका प्रश्न",
        "question_placeholder": "यहां अपनी समस्या बताएं...",
        "ask_ai": "✨ ConsumerCare AI से पूछें",
        "ai_answer": "💙 ConsumerCare AI का उत्तर",
        "ai_loading": "AI आपका उत्तर तैयार कर रहा है...",
        "enter_question": "कृपया अपना प्रश्न दर्ज करें।",
        "footer": "ConsumerCare AI | स्मार्ट सहायता • आसान समाधान",
        "powered": "Generative AI द्वारा संचालित | हैकathon डेमो",
        "language_instruction": "Answer in simple Hindi."
    },

    "Telugu": {
        "tagline": "Mee nammakamaina customer support assistant",
        "choose_language": "🌐 Bhashanu enchukondi",
        "home": "🏠 Home",
        "help_center": "Sahayam Kendram",
        "track": "Mee package track cheyandi",
        "shipping": "Delivery samayam mariyu charges",
        "returns": "Returns mariyu Replacements",
        "return_status": "Return sthiti",
        "refund_status": "Refund sthiti",
        "cashback": "Cashback mariyu Transactions",
        "orders": "Orders mariyu Payments",
        "more_help": "Marinta Sahayam",
        "hero": "Ee roju memu meeku ela sahayam cheyagalamu?",
        "hero_text": "Orders, deliveries, returns mariyu refunds — anni oke chota.",
        "search_help": "🔎 Sahayam kosam vethakandi",
        "search_label": "Meeku denilo sahayam kavali?",
        "search_placeholder": "Naa order track cheyali, refund check cheyali...",
        "search_button": "Sahayam Vethakandi",
        "explore": "📦 Sahayam amshalu chudandi",
        "assistance": "💙 Marinta sahayam kavala?",
        "assistance_text": "Mee consumer questions ni ConsumerCare AI ni adagandi.",
        "track_title": "🚚 Mee package track cheyandi",
        "track_text": "Delivery vivaralu chudataniki demo order ID enter cheyandi.",
        "order_id": "Order ID",
        "track_button": "Order Track Cheyandi",
        "order_found": "Demo order dorikindi!",
        "price": "Dhara",
        "shipping_label": "Shipping",
        "status": "Sthiti",
        "delivery": "Delivery",
        "sample_tracking": "Idi project demo kosam sample tracking data.",
        "order_not_found": "Order dorakaledu. CC1001, CC1002 leka CC1003 try cheyandi.",
        "shipping_title": "⚡ Delivery Samayam mariyu Charges",
        "standard": "🚚 Standard Delivery",
        "standard_days": "Delivery samayam: 3–5 business days",
        "standard_charge": "Demo shipping charge: ₹40",
        "express": "⚡ Express Delivery",
        "express_days": "Delivery samayam: 1–2 business days",
        "express_charge": "Demo shipping charge: ₹100",
        "free_shipping": "🎁 Free Shipping",
        "free_shipping_text": "₹999 paina demo orders ki free shipping.",
        "demo_policy": "Ivi demo policies matrame, nijamaina company charges kavu.",
        "returns_title": "↩️ Returns mariyu Replacements",
        "select_order": "Mee demo order enchukondi",
        "product": "Product",
        "reason": "Return leka Replacement ki karanam",
        "defective": "Defective Product",
        "wrong_item": "Wrong Item Received",
        "damaged": "Product Damaged",
        "unexpected": "Product nachaledu",
        "other": "Other",
        "what_would_you_like": "Meeku em kavali?",
        "return_refund": "Return & Refund",
        "replacement": "Replacement",
        "submit_request": "Request Submit Cheyandi",
        "request_success": "Demo request vijayavantanga submit ayyindi!",
        "request_demo": "Ee demo nijamaina company ki request pampadu.",
        "check_return_title": "📋 Return Sthiti Check Cheyandi",
        "check_return": "Return Check Cheyandi",
        "return_label": "Return Sthiti",
        "check_refund_title": "💰 Refund Sthiti Check Cheyandi",
        "check_refund": "Refund Check Cheyandi",
        "refund_label": "Refund Sthiti",
        "refund_timing": "Refund samayam seller mariyu payment method pai adharapadutundi.",
        "cashback_title": "🎁 Cashback mariyu Transactions",
        "balance": "💰 Demo Cashback Balance",
        "reward_text": "Project demo kosam sample reward balance.",
        "transaction": "💳 Demo Transaction",
        "transaction_id": "Transaction ID",
        "amount": "Amount",
        "successful": "Successful",
        "demo_transaction": "Demo transaction vivaralu matrame.",
        "orders_title": "🛒 Orders mariyu Payments",
        "order_info": "Order samacharam chudataniki order enchukondi.",
        "demo_order": "Demo Order ID",
        "payment_info": "Nijamaina payment samasya kosam seller leka payment provider ni sampradinchandi.",
        "more_title": "❓ Marinta Sahayam",
        "ask_text": "Consumer support kosam ConsumerCare AI ni adagandi.",
        "your_question": "Mee Question",
        "question_placeholder": "Mee samasyanu ikkada vivarinchandi...",
        "ask_ai": "✨ ConsumerCare AI ni adagandi",
        "ai_answer": "💙 ConsumerCare AI Answer",
        "ai_loading": "AI mee answer siddham chestondi...",
        "enter_question": "Dayachesi mee question enter cheyandi.",
        "footer": "ConsumerCare AI | Smart Support • Simple Solutions",
        "powered": "Generative AI Powered | Hackathon Demo",
        "language_instruction": "Answer in simple Telugu."
    }
}

# Translation helper
def t(key):
    return translations[language].get(key, translations["English"].get(key, key))


# ---------------- DEMO ORDER DATABASE ----------------

orders = {
    "CC1001": {
        "item": "Wireless Headphones",
        "price": "₹1,499",
        "delivery": "25 December 2026",
        "shipping": "Standard Delivery",
        "order_status": "Shipped",
        "return_status": "Eligible for Return",
        "refund_status": "Not Initiated"
    },
    "CC1002": {
        "item": "Smart Watch",
        "price": "₹2,499",
        "delivery": "26 December 2026",
        "shipping": "Express Delivery",
        "order_status": "Out for Delivery",
        "return_status": "Eligible for Return",
        "refund_status": "Not Initiated"
    },
    "CC1003": {
        "item": "Bluetooth Speaker",
        "price": "₹999",
        "delivery": "Delivered",
        "shipping": "Standard Delivery",
        "order_status": "Delivered",
        "return_status": "Return Requested",
        "refund_status": "Refund Processing"
    }
}

# ---------------- WEBSITE CSS ----------------

st.markdown("""
<style>
.stApp { background: #f4f7fb; }
.block-container { max-width: 1150px; padding-top: 1.5rem; }
.brand { font-size: 32px; font-weight: 900; color: #173b70; }
.hero {
    background: linear-gradient(120deg, #173b70, #3478e5);
    color: white; padding: 35px; border-radius: 20px; margin: 20px 0;
}
.hero h1 { color: white; font-size: 34px; }
.hero p { color: #e3edff; font-size: 17px; }
.card {
    background: white; border: 1px solid #dce5f2;
    padding: 20px; border-radius: 16px; margin-bottom: 15px;
}
div.stButton > button {
    background: white; color: #173b70; border: 1px solid #dce5f2;
    border-radius: 14px; min-height: 85px; font-weight: 600;
}
div.stButton > button:hover {
    background: #eaf2ff; border-color: #3478e5; color: #173b70;
}
.footer { text-align: center; color: #8090a5; padding: 25px; }
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

col1, col2 = st.columns([3, 1])

with col1:
    st.markdown(
        '<div class="brand">🛍️ ConsumerCare <span style="color:#3478e5">AI</span></div>',
        unsafe_allow_html=True
    )
    st.caption("Your trusted customer support assistant")

with col2:
    language = st.selectbox(
        "🌐 Choose Language",
        ["English", "Hindi", "Telugu"]
    )

# ---------------- NAVIGATION ----------------

if "page" not in st.session_state:
    st.session_state.page = "Home"

if st.sidebar.button(t("home"), use_container_width=True):
    st.session_state.page = "Home"

st.sidebar.title(t("help_center"))

menu_keys = [
    "track", "shipping", "returns", "return_status",
    "refund_status", "cashback", "orders", "more_help"
]

menu_pages = [
    "Track Your Package", "Shipping Speed & Charges",
    "Returns & Replacements", "Return Status",
    "Refund Status", "Cashback & Transactions",
    "Orders & Payments", "More Help"
]

for key, page_name in zip(menu_keys, menu_pages):
    if st.sidebar.button(t(key), use_container_width=True):
        st.session_state.page = page_name

page = st.session_state.page

# ---------------- HOME PAGE ----------------

if page == "Home":

    st.markdown(f"""
    <div class="hero">
    <h1>{t("hero")}</h1>
    <p>{t("hero_text")}</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader(t("search_help"))

    search = st.text_input(
        t("search_label"),
        placeholder=t("search_placeholder")
    )

    if st.button(t("search_button")):
        if search.strip():
            st.session_state.question = search
            st.session_state.page = "More Help"
            st.rerun()

    st.subheader(t("explore"))

    for i in range(0, 8, 4):
        cols = st.columns(4)

        for j, col in enumerate(cols):
            index = i + j
            emoji = ["🚚", "⚡", "↩️", "📋", "💰", "🎁", "🛒", "❓"][index]

            with col:
                if st.button(
                    f"{emoji}\n\n{t(menu_keys[index])}",
                    key=f"home_{index}",
                    use_container_width=True
                ):
                    st.session_state.page = menu_pages[index]
                    st.rerun()

    st.markdown(f"""
    <div class="card">
    <h3>{t("assistance")}</h3>
    <p>{t("assistance_text")}</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- TRACKING ----------------

elif page == "Track Your Package":

    st.title(t("track_title"))
    st.write(t("track_text"))

    order_id = st.text_input(t("order_id"), placeholder="Example: CC1001")

    if st.button(t("track_button")):

        if order_id.upper() in orders:
            order = orders[order_id.upper()]
            st.success(t("order_found"))

            st.markdown(f"""
            <div class="card">
            <h3>📦 {order['item']}</h3>
            <p><b>{t("order_id")}:</b> {order_id.upper()}</p>
            <p><b>{t("price")}:</b> {order['price']}</p>
            <p><b>{t("shipping_label")}:</b> {order['shipping']}</p>
            <p><b>{t("status")}:</b> {order['order_status']}</p>
            <p><b>{t("delivery")}:</b> {order['delivery']}</p>
            </div>
            """, unsafe_allow_html=True)

            st.info(t("sample_tracking"))

        else:
            st.error(t("order_not_found"))

# ---------------- SHIPPING ----------------

elif page == "Shipping Speed & Charges":

    st.title(t("shipping_title"))

    st.markdown(f"""
    <div class="card">
    <h3>{t("standard")}</h3>
    <p>{t("standard_days")}</p>
    <p>{t("standard_charge")}</p>
    </div>
    <div class="card">
    <h3>{t("express")}</h3>
    <p>{t("express_days")}</p>
    <p>{t("express_charge")}</p>
    </div>
    <div class="card">
    <h3>{t("free_shipping")}</h3>
    <p>{t("free_shipping_text")}</p>
    </div>
    """, unsafe_allow_html=True)

    st.caption(t("demo_policy"))

# ---------------- RETURNS ----------------

elif page == "Returns & Replacements":

    st.title(t("returns_title"))

    order_id = st.selectbox(t("select_order"), list(orders.keys()))

    st.write(t("product") + ":", orders[order_id]["item"])

    reason = st.selectbox(
        t("reason"),
        [
            t("defective"), t("wrong_item"), t("damaged"),
            t("unexpected"), t("other")
        ]
    )

    action = st.radio(
        t("what_would_you_like"),
        [t("return_refund"), t("replacement")]
    )

    if st.button(t("submit_request")):
        st.success(t("request_success"))
        st.info(f"Order: {order_id} | Request: {action} | Reason: {reason}")
        st.caption(t("request_demo"))

# ---------------- RETURN STATUS ----------------

elif page == "Return Status":

    st.title(t("check_return_title"))

    order_id = st.selectbox(t("select_order"), list(orders.keys()))

    if st.button(t("check_return")):
        st.info(f"{t('return_label')}: {orders[order_id]['return_status']}")

# ---------------- REFUND STATUS ----------------

elif page == "Refund Status":

    st.title(t("check_refund_title"))

    order_id = st.selectbox(t("select_order"), list(orders.keys()))

    if st.button(t("check_refund")):
        st.info(f"{t('refund_label')}: {orders[order_id]['refund_status']}")
        st.write(t("refund_timing"))

# ---------------- CASHBACK ----------------

elif page == "Cashback & Transactions":

    st.title(t("cashback_title"))

    st.markdown(f"""
    <div class="card">
    <h3>{t("balance")}</h3>
    <h2>₹150</h2>
    <p>{t("reward_text")}</p>
    </div>
    <div class="card">
    <h3>{t("transaction")}</h3>
    <p>{t("transaction_id")}: TXN2026001</p>
    <p>{t("amount")}: ₹1,499</p>
    <p>{t("status")}: {t("successful")}</p>
    </div>
    """, unsafe_allow_html=True)

    st.caption(t("demo_transaction"))

# ---------------- ORDERS & PAYMENTS ----------------

elif page == "Orders & Payments":

    st.title(t("orders_title"))
    st.write(t("order_info"))

    order_id = st.selectbox(t("demo_order"), list(orders.keys()))

    st.write(t("product") + ":", orders[order_id]["item"])
    st.write(t("price") + ":", orders[order_id]["price"])
    st.write(t("status") + ":", orders[order_id]["order_status"])

    st.info(t("payment_info"))

# ---------------- AI ASSISTANT ----------------

elif page == "More Help":

    st.title(t("more_title"))
    st.write(t("ask_text"))

    question = st.text_area(
        t("your_question"),
        value=st.session_state.get("question", ""),
        placeholder=t("question_placeholder")
    )

    if st.button(t("ask_ai")):

        if question.strip():

            try:
                client = genai.Client(api_key=api_key)

                prompt = f"""
                You are ConsumerCare AI, a customer support assistant.

                Help with orders, shipping, refunds, returns,
                replacements, payments and consumer rights.

                Never pretend to access real orders or payments.
                Do not invent tracking information or company policies.
                Clearly explain when information is only general guidance.

                {t("language_instruction")}

                Customer question: {question}
                """

                with st.spinner(t("ai_loading")):
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt
                    )

                st.subheader(t("ai_answer"))
                st.write(response.text)

            except Exception as e:
                st.error(f"AI Error: {e}")

        else:
            st.warning(t("enter_question"))

# ---------------- FOOTER ----------------

st.markdown(f"""
<div class="footer">
{t("footer")}<br>
{t("powered")}
</div>
""", unsafe_allow_html=True)