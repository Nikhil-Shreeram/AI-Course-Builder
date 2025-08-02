import os
import google.generativeai as genai
import json

# Configure the Gemini API
# Make sure to set your GOOGLE_API_KEY in your docker-compose.yml
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def generate_course_structure_from_text(topic: str, scraped_text: str):
    """
    Uses the Gemini API to generate a structured course (lessons and exercises)
    from a block of scraped text.
    """
    print("Generating course structure with AI...")

    model = genai.GenerativeModel('gemini-2.5-flash-preview-05-20')

    # Define the desired JSON schema for the output
    generation_config = {
        "response_mime_type": "application/json",
        "response_schema": {
            "type": "OBJECT",
            "properties": {
                "lessons": {
                    "type": "ARRAY",
                    "items": {
                        "type": "OBJECT",
                        "properties": {
                            "title": {"type": "STRING"},
                            "content": {"type": "STRING"},
                            "exercises": {
                                "type": "ARRAY",
                                "items": {
                                    "type": "OBJECT",
                                    "properties": {
                                        "question": {"type": "STRING"},
                                        "answer": {"type": "STRING"},
                                        "choices": {
                                            "type": "OBJECT",
                                            "properties": {
                                                "A": {"type": "STRING"},
                                                "B": {"type": "STRING"},
                                                "C": {"type": "STRING"},
                                                "D": {"type": "STRING"},
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }

    prompt = f"""
    Based on the following text about '{topic}', please create a structured and highly detailed online course.

    **Instructions for Regular Lessons:**
    1.  **Lesson Count:** Generate at least 5 high-quality, comprehensive lessons based on the text. You can create more if the text supports it.
    2.  **CRITICAL RULE:** Every single lesson you generate MUST have a meaningful, descriptive title. Do NOT generate any "Untitled Lesson" or lessons with empty titles. This is the most important rule.
    3.  **Content:** For each lesson, write a detailed, in-depth summary of the key points. The content should be substantial, with multiple paragraphs.
    4.  **Formatting:** Use Markdown. All sub-headings must be bold (e.g., **Sub-heading**).
    5.  **Spacing:** CRITICAL: After each paragraph, you MUST add a blank line to create a proper paragraph break in Markdown. Do not use '\\n' characters. For example:
        **This is a Sub-heading.**
        This is the paragraph that follows.

        **This is the next Sub-heading.**
        This is the next paragraph.
    6.  **Exercises:** Each lesson should have 2-3 practice exercises.

    **Instructions for Final Quiz:**
    1.  **Final Lesson:** After all the regular lessons, add one final lesson.
    2.  **Quiz Title:** The title of this final lesson must be exactly "Final Quiz".
    3.  **Quiz Content:** The 'content' field for the "Final Quiz" lesson MUST be an empty string.
    4.  **Quiz Questions:** The "Final Quiz" lesson must contain exactly 10 multiple-choice questions that cover the entire topic. Each question must have four choices (A, B, C, D) and a correct answer.

    Scraped Text:
    ---
    {scraped_text[:15000]} 
    ---

    Please provide the output in the specified JSON format.
    """

    try:
        response = model.generate_content(prompt, generation_config=generation_config)
        course_data = json.loads(response.text)

        # --- FINAL FIX: Programmatically filter out any untitled lessons ---
        if 'lessons' in course_data:
            filtered_lessons = [
                lesson for lesson in course_data['lessons']
                if lesson.get('title') and 'untitled' not in lesson.get('title', '').lower()
            ]
            course_data['lessons'] = filtered_lessons

        return course_data
        
    except Exception as e:
        print(f"Error generating course structure with AI: {e}")
        return None
