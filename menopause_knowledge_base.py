"""
Menopause Knowledge Base Module
Loads knowledge from separate JSON files for easy editing and expansion
"""

import json
import os
from pathlib import Path

class MenopauseKnowledgeBase:
    def __init__(self, knowledge_base_dir=None):
        """
        Initialize knowledge base by loading from JSON files
        
        Args:
            knowledge_base_dir: Directory containing knowledge base JSON files.
                              If None, uses 'knowledge_base' directory relative to this file.
        """
        # Determine knowledge base directory
        if knowledge_base_dir is None:
            # Get directory of this file
            current_dir = Path(__file__).parent
            knowledge_base_dir = current_dir / "knowledge_base"
        else:
            knowledge_base_dir = Path(knowledge_base_dir)
        
        self.knowledge_base_dir = knowledge_base_dir
        
        # Load knowledge base files
        self.knowledge_base = self._load_knowledge_base()
        self.language_keywords = self._load_language_keywords()
        self.greetings = self._load_greetings()
        self.farewells = self._load_farewells()
    
    def _load_json_file(self, filename):
        """Load and parse a JSON file"""
        filepath = self.knowledge_base_dir / filename
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Warning: {filename} not found at {filepath}. Using empty data.")
            return {}
        except json.JSONDecodeError as e:
            print(f"Error: Invalid JSON in {filename}: {e}")
            return {}
    
    def _load_knowledge_base(self):
        """Load main knowledge base from JSON"""
        data = self._load_json_file("knowledge_base.json")
        
        # Convert to old format for compatibility
        knowledge_base = {
            "english": {}
        }
        
        if "topics" in data:
            knowledge_base["english"] = data["topics"]
        
        # Store fuzzy topics separately
        self.fuzzy_topics = data.get("fuzzy_topics", {})
        self.default_response = data.get("default_response", 
            "I understand you're asking about menopause. I have comprehensive medical knowledge about menopause and can help with: symptoms (hot flashes, mood changes, sleep issues), treatments (HRT, lifestyle changes), health concerns (bone health, heart health, mental health), diet and nutrition, exercise recommendations, and more. Could you please ask a more specific question? For example: 'What are the symptoms of menopause?' or 'How to manage hot flashes?'")
        
        return knowledge_base
    
    def _load_language_keywords(self):
        """Load language-specific keywords from JSON"""
        return self._load_json_file("language_keywords.json")
    
    def _load_greetings(self):
        """Load greetings from JSON"""
        return self._load_json_file("greetings.json")
    
    def _load_farewells(self):
        """Load farewells from JSON"""
        return self._load_json_file("farewells.json")
    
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
        if hasattr(self, 'fuzzy_topics'):
            for topic_key, answer in self.fuzzy_topics.items():
                if topic_key in query_lower:
                    return answer
        
        # Intelligent default response
        if hasattr(self, 'default_response'):
            return self.default_response
        
        return "I understand you're asking about menopause. I have comprehensive medical knowledge about menopause and can help with: symptoms (hot flashes, mood changes, sleep issues), treatments (HRT, lifestyle changes), health concerns (bone health, heart health, mental health), diet and nutrition, exercise recommendations, and more. Could you please ask a more specific question? For example: 'What are the symptoms of menopause?' or 'How to manage hot flashes?'"
    
    def get_greeting(self, language="english"):
        """Get greeting in the specified language"""
        return self.greetings.get(language, self.greetings.get("english", "Hello! I'm your menopause care assistant. How can I help you today?"))
    
    def get_farewell(self, language="english"):
        """Get farewell message in the specified language"""
        return self.farewells.get(language, self.farewells.get("english", "Thank you for using the menopause care assistant. Take care and stay healthy!"))
    
    def reload(self):
        """Reload knowledge base from JSON files (useful for updates without restart)"""
        self.knowledge_base = self._load_knowledge_base()
        self.language_keywords = self._load_language_keywords()
        self.greetings = self._load_greetings()
        self.farewells = self._load_farewells()
        print("Knowledge base reloaded successfully!")
