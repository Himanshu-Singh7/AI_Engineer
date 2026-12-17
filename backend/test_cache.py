
from app.services.chat_service import RESUME_PATH
from app.services.resume_service import get_resume_text

# First call: PDF read hoga
get_resume_text(RESUME_PATH)

# Second call: Cache se resume milega
get_resume_text(RESUME_PATH)

# Cache statistics
print(get_resume_text.cache_info())
