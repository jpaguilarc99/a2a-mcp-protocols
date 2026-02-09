from datetime import datetime

from google.adk.agents.llm_agent import LlmAgent

from google.adk.sessions import InMemorySessionService
from google.adk.memory.in_memory_memory_service import InMemoryMemoryService
from google.adk.artifacts import InMemoryArtifactService

from google.adk.runners import Runner

from google.genai import types 

from dotenv import load_dotenv
load_dotenv()

class TellTimeAgent:
    SUPPORTED_CONTENT_TYPES = ["text", "text/plain"]

    def __init__(self):
        """
        Initializes the TellTimeAgent with necessary services and configurations.
        - Creates the LLM agent 
        - Sets up in-memory session, memory, and artifact services
        """
        self._agent = self._build_agent()
        self._user_id = "time_agent_user"

        self._runner = Runner(
            app_name=self._agent.name,
            agent=self._agent,
            artifact_service=InMemoryArtifactService(),
            session_service=InMemorySessionService(),
            memory_service=InMemoryMemoryService(),
        )
    
    def _build_agent(self) -> LlmAgent: 
        """
        Builds and returns an instance of the LlmAgent with specific configurations.
        """
        return LlmAgent(
            model="gemini-1.5-flash-latest",
            name="tell_time_agent",
            description="An agent that tells the current time when asked.",
            instruction="Reply with the current time when asked 'What time is it?' or similar questions. If the question is not about the time, respond with 'I can only tell the time.'"
        )
    
    def invoke(self, query: str, session_id: str) -> str:
        """
        Invokes the agent with a given query and session ID.
        - Validates the content type of the query
        - Runs the agent and returns the response
        """
        session = self._runner.session_service.get_session(
            app_name=self._agent.name,
            user_id=self._user_id,
            session_id=session_id
        )

        if session is None:
            session = self._runner.session_service.create_session(
                app_name=self._agent.name,
                user_id=self._user_id,
                session_id=session_id,
                state={}
            )

        content = types.Content(
            role="user",
            parts=[types.Part.from_text(text=query)]
        )

        events = list(self._runner.run(
            user_id=self._user_id,
            session_id=session_id,
            new_message=content
        ))

        if not events or not events[-1].message or not events[-1].message.parts:
            return ""
        
        return "\n".join([p.text for p in events[-1].message.parts if p.text])
    
    async def stream(self, query: str, session_id: str):
        yield {
            "is_task_complete": True,
            "content": f"The current time is: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        }