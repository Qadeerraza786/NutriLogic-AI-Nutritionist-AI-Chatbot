# ============================================================================
# MEMORY MANAGEMENT MODULE
# ============================================================================
# This module handles all chat session persistence using JSON file storage.
# Functions:
# - Initialize sessions and create database file
# - Save messages to both session state and JSON file
# - Load all historical chat sessions
# - Delete specific chat sessions
# ============================================================================

# Import Streamlit for session state management
import streamlit as st
# Import JSON for file-based data storage
import json
# Import os for file system operations
import os
# Import datetime for generating unique session IDs
from datetime import datetime

# ============================================================================
# CONSTANTS
# ============================================================================
# File path where all chat sessions are stored
# Format: {"sessions": {"session_id": [messages]}}
DB_FILE = "chat_history.json"

# ============================================================================
# SESSION INITIALIZATION
# ============================================================================
def init_session():
    """
    Initializes the database and the current active session.
    
    Creates chat_history.json if it doesn't exist.
    Generates new session_id if one doesn't exist in session state.
    Initializes empty messages list for new sessions.
    """
    # Check if database file exists, create it if missing
    if not os.path.exists(DB_FILE):
        # Create new JSON file with empty sessions dictionary
        with open(DB_FILE, "w") as f:
            json.dump({"sessions": {}}, f)

    # Check if session_id exists in Streamlit session state
    if "session_id" not in st.session_state:
        # Generate unique session ID using current timestamp
        # Format: YYYYMMDD_HHMMSS (e.g., "20241215_143022")
        st.session_state.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        # Initialize empty messages list for new session
        st.session_state.messages = []

# ============================================================================
# LOAD ALL SESSIONS
# ============================================================================
def load_all_sessions():
    """
    Retrieves all historical chats from the JSON database.
    
    Returns:
        dict: Dictionary of all sessions {session_id: [messages]}
        Returns empty dict if file doesn't exist or has no sessions.
    """
    # Check if database file exists
    if os.path.exists(DB_FILE):
        # Open and read JSON file
        with open(DB_FILE, "r") as f:
            # Parse JSON data
            data = json.load(f)
            # Return sessions dictionary, or empty dict if key doesn't exist
            return data.get("sessions", {})
    # Return empty dict if file doesn't exist
    return {}

# ============================================================================
# ADD MESSAGE
# ============================================================================
def add_message(role, content):
    """
    Saves message to session state and persists it to the JSON file.
    
    Args:
        role (str): Message role - "system", "user", or "assistant"
        content (str): Message text content
    
    This function:
    1. Adds message to Streamlit session state (in-memory)
    2. Saves entire conversation to JSON file (persistent storage)
    """
    # Add message to in-memory session state
    # Format: {"role": "user", "content": "Hello"}
    st.session_state.messages.append({"role": role, "content": content})
    
    # Check if database file exists before writing
    if os.path.exists(DB_FILE):
        # Read current database contents
        with open(DB_FILE, "r") as f:
            data = json.load(f)
        
        # Update current session with all messages (including new one)
        # This overwrites the session, ensuring it's always up-to-date
        data["sessions"][st.session_state.session_id] = st.session_state.messages
        
        # Write updated data back to file
        with open(DB_FILE, "w") as f:
            # Use indent=4 for readable JSON formatting
            json.dump(data, f, indent=4)

# ============================================================================
# DELETE SESSION
# ============================================================================
def delete_session(session_id):
    """
    Permanently removes a session from the JSON database.
    
    Args:
        session_id (str): Unique identifier of session to delete
    
    Returns:
        bool: True if session was deleted, False if not found or file missing
    """
    # Check if database file exists
    if os.path.exists(DB_FILE):
        # Read current database contents
        with open(DB_FILE, "r") as f:
            data = json.load(f)
        
        # Check if session exists in database
        if session_id in data["sessions"]:
            # Delete the session from dictionary
            del data["sessions"][session_id]
            
            # Write updated data back to file (without deleted session)
            with open(DB_FILE, "w") as f:
                json.dump(data, f, indent=4)
            
            # Return True to indicate successful deletion
            return True
    
    # Return False if file doesn't exist or session not found
    return False
