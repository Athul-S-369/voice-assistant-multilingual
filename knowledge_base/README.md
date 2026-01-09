# Knowledge Base Directory

This directory contains all the knowledge base files for the Menopause Care Voice Assistant. The knowledge is stored in JSON format for easy editing and expansion.

## File Structure

- **`knowledge_base.json`** - Main knowledge base with topics, questions, and answers
- **`language_keywords.json`** - Language-specific keywords for better matching
- **`greetings.json`** - Greeting messages in all supported languages
- **`farewells.json`** - Farewell messages in all supported languages

## How to Add New Knowledge

### Adding a New Topic

1. Open `knowledge_base.json`
2. Find the `"topics"` section
3. Add a new entry with this format:

```json
"your_topic_name": {
  "question": ["keyword1", "keyword2", "keyword3"],
  "answer": "Your detailed answer here. Make it comprehensive and helpful."
}
```

**Example:**
```json
"hormone_therapy": {
  "question": ["hormone therapy", "hrt", "hormone replacement"],
  "answer": "Hormone Replacement Therapy (HRT) involves taking medications containing female hormones to replace the ones the body no longer makes after menopause. It can help relieve symptoms like hot flashes and vaginal dryness, but it has both benefits and risks that should be discussed with your doctor."
}
```

### Adding Fuzzy Topics

Fuzzy topics are matched by keyword presence in the query. To add one:

1. Open `knowledge_base.json`
2. Find the `"fuzzy_topics"` section
3. Add a new entry:

```json
"your_keyword": "Your answer here when this keyword is found in the query."
```

**Example:**
```json
"progesterone": "Progesterone is a hormone that works with estrogen. During menopause, progesterone levels also decrease. Combined HRT includes both estrogen and progesterone, which is important for women who still have their uterus to prevent uterine cancer."
```

### Adding Language-Specific Keywords

To help the system recognize questions in different languages:

1. Open `language_keywords.json`
2. Find the language section (e.g., `"hindi"`)
3. Add keywords for existing topics:

```json
"hindi": {
  "your_topic_name": ["कीवर्ड1", "कीवर्ड2"],
  "existing_topic": ["नया कीवर्ड"]
}
```

## Best Practices

1. **Use clear, descriptive topic names** - Use snake_case (e.g., `hot_flashes`, `bone_health`)

2. **Add multiple keywords** - Include various ways people might ask about the topic:
   - Synonyms
   - Common phrases
   - Question formats

3. **Write comprehensive answers** - Include:
   - Clear explanations
   - Practical advice
   - When to consult a doctor
   - Actionable steps

4. **Keep answers conversational** - Write as if speaking to the user directly

5. **Update language keywords** - When adding new topics, add keywords in all supported languages

## Supported Languages

- English
- Hindi (हिंदी)
- Bengali (বাংলা)
- Telugu (తెలుగు)
- Tamil (தமிழ்)
- Marathi (मराठी)
- Gujarati (ગુજરાતી)
- Kannada (ಕನ್ನಡ)
- Malayalam (മലയാളം)
- Punjabi (ਪੰਜਾਬੀ)
- Urdu (اردو)

## Testing Your Changes

After adding new knowledge:

1. Restart the Flask application
2. Test with questions using your new keywords
3. Verify the answer is returned correctly
4. Test in different languages if you added language keywords

## Notes

- The system automatically loads these JSON files on startup
- No code changes needed when adding new knowledge
- JSON files must be valid (use a JSON validator if unsure)
- The system matches queries using both exact keywords and fuzzy matching

