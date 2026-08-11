import random

class AIService:
    """
    AgriGuard AI Service Proxy Layer
    Provides structured AI analysis for vision scan uploads and voice inputs.
    Includes a realistic fallback/demo mode for hackathon presentations.
    """

    SAMPLE_DIAGNOSES = [
        {
            "issue_name": "Rice Blast / Leaf Spot (Fungal)",
            "disease_probability": 76,
            "health_score": 68,
            "ai_confidence": 87,
            "risk_level": "HIGH",
            "symptoms": ["Spindle-shaped spots on leaves", "Yellowing around lesions", "Leaf tip drying"],
            "explainable_reasons": [
                "High relative humidity (>75%) in Vijayawada region",
                "Leaf surface moisture retention over 10 hours",
                "Crop variety BPT-5204 is moderately susceptible during tillering stage"
            ],
            "recommended_actions": [
                "Drain excess standing water from the field",
                "Refrain from applying excess nitrogenous fertilizers",
                "Apply recommended bio-agents (Trichoderma viride) if certified locally",
                "Monitor leaf spread every 24 hours"
            ],
            "low_confidence_flag": False
        },
        {
            "issue_name": "Nitrogen / Micronutrient Deficiency",
            "disease_probability": 64,
            "health_score": 75,
            "ai_confidence": 82,
            "risk_level": "MODERATE",
            "symptoms": ["General pale green/yellowish leaves starting from tips", "Stunted tillering growth"],
            "explainable_reasons": [
                "Leaching of soluble nitrates caused by recent heavy rainfall",
                "Saturated clay loam soil temporarily locking nutrient uptake"
            ],
            "recommended_actions": [
                "Apply split dose of nitrogen (urea) only after field water recedes",
                "Foliar spray of 1% zinc sulphate solution if yellowing persists"
            ],
            "low_confidence_flag": False
        },
        {
            "issue_name": "Early Stem Borer Infestation",
            "disease_probability": 48,
            "health_score": 59,
            "ai_confidence": 55,  # Low confidence trigger!
            "risk_level": "HIGH",
            "symptoms": ["Dead hearts in young tillers", "Tiny bore holes near leaf sheath base"],
            "explainable_reasons": [
                "Visual image resolution leaves stem base ambiguous",
                "Overlapping symptoms with moisture wilt"
            ],
            "recommended_actions": [
                "Manually inspect stem base for egg masses or frass",
                "Avoid spraying non-specific chemicals immediately",
                "Escalate image scan to Expert Agronomist review"
            ],
            "low_confidence_flag": True
        }
    ]

    @classmethod
    def analyze_crop_image(cls, image_path, crop_name="Rice", variety="BPT-5204"):
        # Select diagnosis based on random sample or image features in demo mode
        diagnosis = random.choice(cls.SAMPLE_DIAGNOSES)
        
        return {
            "crop_name": crop_name,
            "variety": variety,
            "issue_name": diagnosis["issue_name"],
            "disease_probability": diagnosis["disease_probability"],
            "health_score": diagnosis["health_score"],
            "ai_confidence": diagnosis["ai_confidence"],
            "risk_level": diagnosis["risk_level"],
            "symptoms": diagnosis["symptoms"],
            "explainable_reasons": diagnosis["explainable_reasons"],
            "recommended_actions": diagnosis["recommended_actions"],
            "low_confidence_flag": diagnosis["low_confidence_flag"],
            "disclaimer": "AI recommendations are for decision support. Consult an agronomist before major chemical applications."
        }

    @classmethod
    def process_voice_query(cls, query_text, lang='te'):
        query_lower = query_text.lower()
        
        # Check for yellow leaves query (e.g., "నా వరి ఆకులు పసుపుగా మారుతున్నాయి")
        if "పసుపు" in query_text or "yellow" in query_lower or "leaf" in query_lower or "ఆకులు" in query_text:
            te_response = "మీ వరి పంటలో పోషక లోపం లేదా పూత తెగులు ఉండవచ్చు. దగ్గరగా ఉన్న ఆకుల ఫోటో తీసి పంపండి."
            en_response = "Your rice crop may have a nutrient deficiency or leaf spots. Please take a clear close-up photo of the leaves and upload it for scan."
            action_suggested = "take_photo"
        elif "వాన" in query_text or "వర్షం" in query_text or "rain" in query_lower or "weather" in query_lower:
            te_response = "రాబోయే 48 గంటల్లో విజయవాడ ప్రాంతంలో మోస్తరు నుండి భారీ వర్షం పడే అవకాశం ఉంది. నీటి పారుదల కాలువలను సరిగ్గా ఉంచండి."
            en_response = "Moderate to heavy rain is expected in Vijayawada region over the next 48 hours. Ensure field drainage channels are clear."
            action_suggested = "view_alert"
        elif "ధర" in query_text or "అమ్మకం" in query_text or "price" in query_lower or "market" in query_lower:
            te_response = "నేడు తెనాలి మార్కెట్‌లో వరి క్వింటాలుకు ₹2,520 ఉత్తమ ధరగా ఉంది. విజయవాడ కంటే ₹140 ఎక్కువ."
            en_response = "Today, Tenali market offers the best price for rice at ₹2,520/quintal, which is ₹140 higher than Vijayawada."
            action_suggested = "view_markets"
        else:
            te_response = "మీ సమస్యనను గ్రహించాము. పంట ఆకుల ఫోటో తీసి పరిశీలనకు పంపండి లేదా నిపుణుడిని సంప్రదించండి."
            en_response = "We received your query. Please snap a photo of the affected crop or connect with an agricultural expert."
            action_suggested = "ask_expert"

        return {
            "query_text": query_text,
            "telugu_response": te_response,
            "english_response": en_response,
            "action_suggested": action_suggested,
            "active_language": lang
        }
