import httpx
from groq import Groq
import json
import todo_service
import datetime
from dotenv import load_dotenv


# טעינת המשתנים
load_dotenv()

# חיבור ל-Groq
http_client = httpx.Client(verify=False)
client = Groq(api_key=os.environ.get("GROQ_API_KEY"), http_client=http_client)

# מעבר למודל חזק הרבה יותר - Llama 3.3 70B
MODEL = "llama-3.3-70b-versatile"

def agent(query):
    today = datetime.date.today()
    tomorrow = today + datetime.timedelta(days=1)
    
    # שלב 1: ניתוח לוגי של הבקשה (הוצאת JSON)
    logic_prompt = f"""
    Today is {today}. Tomorrow is {tomorrow}.
    Your goal is to extract the user's intent into JSON.
    
    For adding a task: {{"action": "add", "data": {{"title": "...", "description": "...", "type": "...", "start_date": "YYYY-MM-DD"}}}}
    For listing tasks: {{"action": "list", "data": {{"start_date": "YYYY-MM-DD"}}}}
    
    CRITICAL: Always put the time of the event inside the 'description' field.
    User query: "{query}"
    """

    try:
        # פנייה ראשונה לקבלת ה-JSON
        logic_res = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "system", "content": "You are a JSON generator. Respond only with valid JSON."},
                      {"role": "user", "content": logic_prompt}],
            response_format={"type": "json_object"},
            temperature=0
        )
        
        raw_json = logic_res.choices[0].message.content
        intent = json.loads(raw_json)
        
        action = intent.get("action")
        data = intent.get("data", {})
        
        # הפעלת ה-Service
        db_result = "לא נמצאו נתונים"
        if action == "add":
            db_result = todo_service.add_task(**data)
        elif action == "list":
            db_result = todo_service.get_tasks(**data)

        # שלב 2: תשובה אנושית ומקצועית
        # שימוש ב-ensure_ascii=False כדי למנוע את ה-u05e8
        system_info = json.dumps(db_result, ensure_ascii=False)
        
        final_prompt = f"""
        User said: {query}
        Data from database: {system_info}
        
        Task: Respond to the user in Hebrew. 
        Be concise, professional, and accurate. 
        If there are multiple tasks, list them clearly with their times.
        """
        
        human_res = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "system", "content": "אתה עוזר אישי מקצועי וענייני. ענה בעברית תקנית."},
                      {"role": "user", "content": final_prompt}],
            temperature=0.3
        )
        
        return human_res.choices[0].message.content

    except Exception as e:
        print(f"Error: {e}")
        return "מצטער, חלה שגיאה בעיבוד הבקשה. נסה שוב."