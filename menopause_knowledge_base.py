"""
Menopause Knowledge Base Module
Contains comprehensive information about menopause in multiple languages
"""

class MenopauseKnowledgeBase:
    def __init__(self):
        self.knowledge_base = {
            "english": {
                "what_is_menopause": {
                    "question": ["what is menopause", "define menopause", "menopause meaning"],
                    "answer": "Menopause is a natural biological process that marks the end of a woman's menstrual cycles. It's diagnosed after 12 months without a menstrual period. Menopause typically occurs in women in their 40s or 50s, with the average age being 51. It happens when the ovaries stop producing eggs and levels of estrogen and progesterone hormones decrease."
                },
                "symptoms": {
                    "question": ["symptoms", "signs", "what are the symptoms", "menopause symptoms"],
                    "answer": "Common menopause symptoms include: irregular periods, hot flashes, night sweats, mood changes, sleep problems, vaginal dryness, decreased libido, weight gain, thinning hair, dry skin, memory problems, and difficulty concentrating. These symptoms can vary in intensity and duration for each woman."
                },
                "hot_flashes": {
                    "question": ["hot flashes", "hot flushes", "what are hot flashes"],
                    "answer": "Hot flashes are sudden feelings of warmth that spread over the body, particularly the face, neck, and chest. They can cause sweating and reddening of the skin. Hot flashes can last from 30 seconds to several minutes and may occur several times a day or just occasionally. They're caused by changes in hormone levels affecting the body's temperature control."
                },
                "treatment": {
                    "question": ["treatment", "how to treat", "remedies", "cure", "medication"],
                    "answer": "Menopause treatment options include: Hormone Replacement Therapy (HRT) to relieve symptoms, lifestyle changes like regular exercise and a healthy diet, avoiding triggers like spicy foods and alcohol, staying cool with layered clothing, practicing relaxation techniques, vaginal lubricants for dryness, and medications for specific symptoms. Always consult with a healthcare provider for personalized treatment."
                },
                "diet": {
                    "question": ["diet", "food", "what to eat", "nutrition", "eating"],
                    "answer": "A healthy diet during menopause should include: calcium-rich foods like dairy and leafy greens for bone health, vitamin D sources, whole grains, fruits and vegetables, lean proteins, foods rich in phytoestrogens like soy, flaxseeds, and legumes. Limit processed foods, sugar, caffeine, and alcohol. Stay hydrated and maintain a balanced diet."
                },
                "exercise": {
                    "question": ["exercise", "workout", "physical activity", "fitness"],
                    "answer": "Regular exercise during menopause helps with: maintaining bone density, managing weight, improving mood, reducing hot flashes, better sleep, and overall health. Recommended activities include: weight-bearing exercises like walking and dancing, strength training, yoga, swimming, and aerobic exercises. Aim for at least 150 minutes of moderate exercise per week."
                },
                "age": {
                    "question": ["age", "when does menopause start", "menopause age"],
                    "answer": "Menopause typically occurs between ages 45 and 55, with the average age being 51. However, it can happen earlier (premature menopause before 40) or later. The transition period before menopause, called perimenopause, can start several years before the final menstrual period."
                },
                "perimenopause": {
                    "question": ["perimenopause", "premenopause", "before menopause"],
                    "answer": "Perimenopause is the transitional period before menopause when the body begins making less estrogen. It can start 8 to 10 years before menopause. During this time, periods may become irregular, and women may experience symptoms like hot flashes, mood changes, and sleep problems. This phase typically begins in the 40s."
                },
                "bone_health": {
                    "question": ["bone", "osteoporosis", "bone health", "bone density"],
                    "answer": "After menopause, declining estrogen levels can lead to bone loss and increased risk of osteoporosis. To maintain bone health: consume adequate calcium (1200mg daily) and vitamin D, do weight-bearing exercises, avoid smoking and excessive alcohol, and consider bone density testing. Your doctor may recommend supplements or medications if needed."
                },
                "mental_health": {
                    "question": ["mood", "depression", "anxiety", "mental health", "emotional"],
                    "answer": "Menopause can affect mental health due to hormonal changes. Common issues include mood swings, irritability, anxiety, and depression. To support mental health: maintain social connections, practice stress-reduction techniques, get regular exercise, ensure adequate sleep, and seek professional help if symptoms are severe or persistent."
                },
                "sleep": {
                    "question": ["sleep", "insomnia", "sleep problems", "can't sleep"],
                    "answer": "Sleep problems during menopause are common and can be caused by hot flashes, night sweats, or hormonal changes. To improve sleep: maintain a regular sleep schedule, keep the bedroom cool, avoid caffeine and alcohol before bed, practice relaxation techniques, exercise regularly but not too close to bedtime, and consider talking to your doctor about treatment options."
                },
                "vaginal_health": {
                    "question": ["vaginal", "dryness", "vaginal health", "intimacy"],
                    "answer": "Vaginal dryness is a common symptom due to decreased estrogen. This can cause discomfort, itching, and pain during intercourse. Solutions include: water-based lubricants, vaginal moisturizers, low-dose vaginal estrogen, regular sexual activity to maintain blood flow, and staying hydrated. Consult your healthcare provider for appropriate treatments."
                },
                "weight_gain": {
                    "question": ["weight", "weight gain", "losing weight", "obesity"],
                    "answer": "Many women experience weight gain during menopause, especially around the abdomen, due to hormonal changes, aging, and lifestyle factors. To manage weight: maintain a healthy diet with portion control, engage in regular physical activity including strength training, get adequate sleep, manage stress, and be patient with your body's changes."
                }
            }
        }
        
        # Add translations for common queries in Indian languages
        self.language_keywords = {
            "hindi": {
                "what_is_menopause": ["रजोनिवृत्ति क्या है", "मेनोपॉज क्या है"],
                "symptoms": ["लक्षण", "रजोनिवृत्ति के लक्षण"],
                "treatment": ["इलाज", "उपचार", "दवा"]
            },
            "bengali": {
                "what_is_menopause": ["মেনোপজ কি", "রজোনিবৃত্তি কি"],
                "symptoms": ["লক্ষণ", "মেনোপজের লক্ষণ"],
                "treatment": ["চিকিৎসা", "ওষুধ"]
            },
            "telugu": {
                "what_is_menopause": ["మెనోపాజ్ అంటే ఏమిటి", "రజోనివృత్తి అంటే ఏమిటి"],
                "symptoms": ["లక్షణాలు", "మెనోపాజ్ లక్షణాలు"],
                "treatment": ["చికిత్స", "మందు"]
            },
            "tamil": {
                "what_is_menopause": ["மாதவிடாய் நிறுத்தம் என்ன", "மெனோபாஸ் என்ன"],
                "symptoms": ["அறிகுறிகள்", "மாதவிடாய் நிறுத்த அறிகுறிகள்"],
                "treatment": ["சிகிச்சை", "மருந்து"]
            },
            "marathi": {
                "what_is_menopause": ["रजोनिवृत्ती काय आहे", "मेनोपॉज काय आहे"],
                "symptoms": ["लक्षणे", "रजोनिवृत्तीची लक्षणे"],
                "treatment": ["उपचार", "औषध"]
            },
            "gujarati": {
                "what_is_menopause": ["મેનોપોઝ શું છે", "રજોનિવૃત્તિ શું છે"],
                "symptoms": ["લક્ષણો", "મેનોપોઝના લક્ષણો"],
                "treatment": ["ઉપચાર", "દવા"]
            },
            "kannada": {
                "what_is_menopause": ["ಮೆನೋಪಾಸ್ ಎಂದರೇನು", "ರಜೋನಿವೃತ್ತಿ ಎಂದರೇನು"],
                "symptoms": ["ಲಕ್ಷಣಗಳು", "ಮೆನೋಪಾಸ್ ಲಕ್ಷಣಗಳು"],
                "treatment": ["ಚಿಕಿತ್ಸೆ", "ಮದ್ದು"]
            },
            "malayalam": {
                "what_is_menopause": ["മെനോപോസ് എന്താണ്", "രജോനിവൃത്തി എന്താണ്"],
                "symptoms": ["ലക്ഷണങ്ങൾ", "മെനോപോസ് ലക്ഷണങ്ങൾ"],
                "treatment": ["ചികിത്സ", "മരുന്ന്"]
            },
            "punjabi": {
                "what_is_menopause": ["ਮੈਨੋਪਾਜ ਕੀ ਹੈ", "ਰਜੋਨਿਵ੍ਰਿਤੀ ਕੀ ਹੈ"],
                "symptoms": ["ਲੱਛਣ", "ਮੈਨੋਪਾਜ ਦੇ ਲੱਛਣ"],
                "treatment": ["ਇਲਾਜ", "ਦਵਾਈ"]
            },
            "urdu": {
                "what_is_menopause": ["مینوپاز کیا ہے", "رجونیت کیا ہے"],
                "symptoms": ["علامات", "مینوپاز کی علامات"],
                "treatment": ["علاج", "دوا"]
            }
        }
    
    def get_answer(self, query, language="english"):
        """Get answer for a query, matching against knowledge base with intelligent matching"""
        query_lower = query.lower().strip()
        
        # Remove common words for better matching
        stop_words = ['the', 'a', 'an', 'is', 'are', 'was', 'were', 'what', 'how', 'when', 'where', 'why', 'tell', 'me', 'about', 'can', 'you', 'i', 'my']
        query_words = [w for w in query_lower.split() if w not in stop_words]
        query_clean = ' '.join(query_words)
        
        # Score-based matching for better results
        best_match = None
        best_score = 0
        
        # Check English knowledge base with scoring
        for topic, data in self.knowledge_base["english"].items():
            score = 0
            for keyword in data["question"]:
                if keyword in query_lower:
                    score += 2  # Exact keyword match
                elif any(word in keyword for word in query_words if len(word) > 3):
                    score += 1  # Partial match
            
            if score > best_score:
                best_score = score
                best_match = data["answer"]
        
        # Check language-specific keywords
        if language != "english" and language in self.language_keywords:
            for topic, keywords in self.language_keywords[language].items():
                for keyword in keywords:
                    if keyword.lower() in query_lower:
                        if topic in self.knowledge_base["english"]:
                            answer = self.knowledge_base["english"][topic]["answer"]
                            if len(answer) > len(best_match) if best_match else True:
                                best_match = answer
                                best_score = 3
        
        # If we have a good match, return it
        if best_match and best_score > 0:
            return best_match
        
        # Try fuzzy matching for common menopause topics
        menopause_topics = {
            'hormone': "Hormonal changes during menopause involve decreasing levels of estrogen and progesterone. These hormones regulate the menstrual cycle and affect many body systems. Hormone Replacement Therapy (HRT) can help manage symptoms but should be discussed with your doctor.",
            'estrogen': "Estrogen is a key hormone that decreases during menopause. Lower estrogen levels cause many menopause symptoms like hot flashes, vaginal dryness, and bone loss. HRT can supplement estrogen, but risks and benefits should be evaluated with your healthcare provider.",
            'period': "Menstrual periods become irregular during perimenopause and eventually stop. Menopause is confirmed after 12 consecutive months without a period. Irregular periods are normal during the transition.",
            'heart': "After menopause, women have increased risk of heart disease due to lower estrogen levels. Maintain heart health through: regular exercise, healthy diet low in saturated fats, managing blood pressure and cholesterol, not smoking, and regular check-ups.",
            'cancer': "Menopause itself doesn't cause cancer, but some cancer treatments can cause early menopause. Regular screenings (mammograms, Pap tests) remain important. Discuss your risk factors and screening schedule with your doctor.",
            'blood pressure': "Blood pressure may increase after menopause. Monitor it regularly, maintain a healthy weight, exercise, limit salt intake, manage stress, and follow your doctor's recommendations for blood pressure control.",
            'cholesterol': "Cholesterol levels often increase after menopause. Maintain healthy levels through: a diet rich in fruits, vegetables, whole grains, and lean proteins; regular exercise; and medications if prescribed by your doctor.",
            'diabetes': "Menopause can affect blood sugar control. Women with diabetes may need to adjust their management plan. Maintain a healthy diet, regular exercise, monitor blood sugar, and work closely with your healthcare team.",
            'thyroid': "Thyroid problems can occur around menopause age. Symptoms can overlap with menopause (fatigue, mood changes). If you have concerns, ask your doctor about thyroid function testing.",
            'urinary': "Urinary issues like incontinence or frequent urination can occur during menopause due to decreased estrogen affecting bladder and urethra. Pelvic floor exercises (Kegels), maintaining a healthy weight, and discussing with your doctor can help.",
            'skin': "Menopause can cause skin changes: dryness, thinning, reduced elasticity, and increased wrinkles. Protect skin with sunscreen, moisturize regularly, stay hydrated, and consider discussing options with a dermatologist.",
            'hair': "Hair changes during menopause include thinning, dryness, and sometimes hair loss. Maintain healthy hair with gentle care, adequate nutrition (especially protein and iron), and discuss significant hair loss with your doctor.",
            'joint': "Joint pain and stiffness can increase during menopause. Stay active with low-impact exercises, maintain a healthy weight, eat anti-inflammatory foods, and discuss persistent pain with your doctor.",
            'memory': "Memory and concentration issues ('brain fog') are common during menopause. Get adequate sleep, exercise regularly, manage stress, stay mentally active, and discuss significant concerns with your doctor.",
            'libido': "Decreased libido during menopause is common due to hormonal changes, fatigue, and other symptoms. Open communication with your partner, addressing other symptoms, and discussing options with your doctor can help.",
            'hrt': "Hormone Replacement Therapy (HRT) can relieve menopause symptoms but has risks and benefits. Types include estrogen-only or combined estrogen-progesterone. Discuss your personal risk factors, family history, and preferences with your doctor.",
            'supplements': "Some supplements may help menopause symptoms: calcium and vitamin D for bone health, omega-3s for heart health, black cohosh (research mixed), and others. Always discuss supplements with your doctor before taking them.",
            'doctor': "Regular healthcare during menopause is important. See your doctor for: annual check-ups, discussing symptoms and treatment options, bone density testing, heart health monitoring, and cancer screenings. Don't hesitate to ask questions.",
            'help': "I'm here to help with menopause information. You can ask me about: symptoms, treatments, diet, exercise, mental health, sleep, bone health, and more. For personalized medical advice, always consult your healthcare provider.",
            'hello': "Hello! I'm your menopause care assistant with comprehensive medical knowledge. I can help answer questions about menopause symptoms, treatments, lifestyle changes, and health concerns. What would you like to know?",
            'hi': "Hi! I'm here to help with menopause-related questions. Feel free to ask me about symptoms, treatments, diet, exercise, or any other menopause concerns. How can I assist you today?"
        }
        
        # Check for topic keywords
        for topic_key, answer in menopause_topics.items():
            if topic_key in query_lower:
                return answer
        
        # Intelligent default response
        return "I understand you're asking about menopause. I have comprehensive medical knowledge about menopause and can help with: symptoms (hot flashes, mood changes, sleep issues), treatments (HRT, lifestyle changes), health concerns (bone health, heart health, mental health), diet and nutrition, exercise recommendations, and more. Could you please ask a more specific question? For example: 'What are the symptoms of menopause?' or 'How to manage hot flashes?'"
    
    def get_greeting(self, language="english"):
        """Get greeting in the specified language"""
        greetings = {
            "english": "Hello! I'm your menopause care assistant. How can I help you today?",
            "hindi": "नमस्ते! मैं आपकी रजोनिवृत्ति देखभाल सहायक हूं। आज मैं आपकी कैसे मदद कर सकती हूं?",
            "bengali": "নমস্কার! আমি আপনার মেনোপজ কেয়ার সহায়ক। আজ আমি আপনাকে কীভাবে সাহায্য করতে পারি?",
            "telugu": "నమస్కారం! నేను మీ మెనోపాజ్ కేర్ అసిస్టెంట్. ఈరోజు నేను మీకు ఎలా సహాయం చేయగలను?",
            "tamil": "வணக்கம்! நான் உங்கள் மாதவிடாய் நிறுத்த பராமரிப்பு உதவியாளர். இன்று நான் உங்களுக்கு எவ்வாறு உதவ முடியும்?",
            "marathi": "नमस्कार! मी तुमची रजोनिवृत्ती काळजी सहाय्यक आहे. आज मी तुम्हाला कशी मदत करू शकते?",
            "gujarati": "નમસ્તે! હું તમારી મેનોપોઝ કેર સહાયક છું. આજે હું તમને કેવી રીતે મદદ કરી શકું?",
            "kannada": "ನಮಸ್ಕಾರ! ನಾನು ನಿಮ್ಮ ಮೆನೋಪಾಸ್ ಕೇರ್ ಅಸಿಸ್ಟೆಂಟ್. ಇಂದು ನಾನು ನಿಮಗೆ ಹೇಗೆ ಸಹಾಯ ಮಾಡಬಲ್ಲೆ?",
            "malayalam": "നമസ്കാരം! ഞാൻ നിങ്ങളുടെ മെനോപോസ് കെയർ അസിസ്റ്റന്റാണ്. ഇന്ന് ഞാൻ നിങ്ങളെ എങ്ങനെ സഹായിക്കാം?",
            "punjabi": "ਸਤ ਸ੍ਰੀ ਅਕਾਲ! ਮੈਂ ਤੁਹਾਡਾ ਮੈਨੋਪਾਜ਼ ਕੇਅਰ ਅਸਿਸਟੈਂਟ ਹਾਂ। ਅੱਜ ਮੈਂ ਤੁਹਾਡੀ ਕਿਵੇਂ ਮਦਦ ਕਰ ਸਕਦਾ ਹਾਂ?",
            "urdu": "السلام علیکم! میں آپ کی مینوپاز کیئر اسسٹنٹ ہوں۔ آج میں آپ کی کس طرح مدد کر سکتا ہوں؟"
        }
        return greetings.get(language, greetings["english"])
    
    def get_farewell(self, language="english"):
        """Get farewell message in the specified language"""
        farewells = {
            "english": "Thank you for using the menopause care assistant. Take care and stay healthy!",
            "hindi": "रजोनिवृत्ति देखभाल सहायक का उपयोग करने के लिए धन्यवाद। अपना ख्याल रखें और स्वस्थ रहें!",
            "bengali": "মেনোপজ কেয়ার সহায়ক ব্যবহার করার জন্য ধন্যবাদ। যত্ন নিন এবং সুস্থ থাকুন!",
            "telugu": "మెనోపాజ్ కేర్ అసిస్టెంట్ ఉపయోగించినందుకు ధన్యవాదాలు। జాగ్రత్తగా ఉండండి మరియు ఆరోగ్యంగా ఉండండి!",
            "tamil": "மாதவிடாய் நிறுத்த பராமரிப்பு உதவியாளரைப் பயன்படுத்தியதற்கு நன்றி। கவனமாக இருங்கள் மற்றும் ஆரோக்கியமாக இருங்கள்!",
            "marathi": "रजोनिवृत्ती काळजी सहाय्यक वापरल्याबद्दल धन्यवाद। काळजी घ्या आणि निरोगी रहा!",
            "gujarati": "મેનોપોઝ કેર સહાયકનો ઉપયોગ કરવા બદલ આભાર. કાળજી રાખો અને તંદુરસ્ત રહો!",
            "kannada": "ಮೆನೋಪಾಸ್ ಕೇರ್ ಅಸಿಸ್ಟೆಂಟ್ ಬಳಸಿದ್ದಕ್ಕಾಗಿ ಧನ್ಯವಾದಗಳು। ಜಾಗರೂಕರಾಗಿರಿ ಮತ್ತು ಆರೋಗ್ಯವಾಗಿರಿ!",
            "malayalam": "മെനോപോസ് കെയർ അസിസ്റ്റന്റ് ഉപയോഗിച്ചതിന് നന്ദി। ശ്രദ്ധാലുവായിരിക്കുകയും ആരോഗ്യമുള്ളവരായിരിക്കുകയും ചെയ്യുക!",
            "punjabi": "ਮੈਨੋਪਾਜ਼ ਕੇਅਰ ਅਸਿਸਟੈਂਟ ਵਰਤਣ ਲਈ ਧੰਨਵਾਦ। ਧਿਆਨ ਰੱਖੋ ਅਤੇ ਸਿਹਤਮੰਦ ਰਹੋ!",
            "urdu": "مینوپاز کیئر اسسٹنٹ استعمال کرنے کا شکریہ۔ خیال رکھیں اور صحت مند رہیں!"
        }
        return farewells.get(language, farewells["english"])

