# ============================================================================
# NUTRILOGIC AI - Main Application File
# ============================================================================
# This is the main Streamlit application file that handles:
# - UI/UX rendering (sidebar, chat interface, styling)
# - User input processing
# - AI response generation and streaming
# - Session management and chat history
# ============================================================================

# Import Streamlit library for building the web interface
import streamlit as st
# Import datetime for generating unique session IDs and timestamps
from datetime import datetime
# Import function to get AI responses from Groq API
from llm import get_response
# Import memory management functions for chat persistence
from memory import init_session, add_message, load_all_sessions, delete_session
# Import the system prompt that defines the AI's behavior and scope
from prompts import SYSTEM_PROMPT

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
# Configure Streamlit page settings
st.set_page_config(
    page_title="NutriLogic AI",  # Browser tab title
    layout="wide"                 # Use full-width layout for better chat experience
)

# ============================================================================
# SESSION INITIALIZATION
# ============================================================================
# Initialize session state and create JSON database if it doesn't exist
# This must run before any other Streamlit operations
init_session()

# ============================================================================
# CUSTOM CSS STYLING
# ============================================================================
# Inject custom CSS to override Streamlit's default styling
# This creates a dark theme with professional SaaS-grade appearance
st.markdown(
    """
    <style>

    /* ---------- GLOBAL THEME ---------- */
    /* Set dark background and white text for entire application */
    .stApp {
        background-color: #0d0d0d;  /* Very dark gray background */
        color: #ffffff;              /* White text for contrast */
    }

    /* ---------- SIDEBAR ROOT (LIMIT OF STREAMLIT) ---------- */
    /* Style the sidebar container with minimal top padding */
    [data-testid="stSidebar"] > div {
        padding-top: 0.75rem !important;  /* Small top padding for brand positioning */
        background-color: #000000;        /* Pure black sidebar background */
        border-right: 1px solid #2d2d2d;   /* Subtle right border for separation */
    }

    /* ---------- BRAND ---------- */
    /* Style the "NutriLogic AI" brand text in sidebar */
    .sidebar-brand {
        font-size: 1.4rem;      /* Large, prominent font size */
        font-weight: 600;        /* Medium-bold weight for emphasis */
        margin-bottom: 1rem;    /* Space below brand before New Chat button */
        color: #ffffff;         /* White text color */
    }

    /* ---------- REMOVE STREAMLIT VERTICAL GAPS ---------- */
    /* Reduce default spacing between sidebar elements for compact layout */
    [data-testid="stSidebar"] .element-container {
        margin-bottom: 0.25rem !important;  /* Minimal spacing between elements */
    }

    /* ---------- NEW CHAT BUTTON ---------- */
    /* Style all buttons in sidebar (New Chat and chat history buttons) */
    [data-testid="stSidebar"] button {
        height: 1.9rem !important;        /* Compact button height */
        padding: 0 0.75rem !important;    /* Horizontal padding only */
        font-size: 0.85rem !important;    /* Smaller font for compact look */
        border-radius: 0.5rem !important; /* Rounded corners */
    }

    /* ---------- CHAT HISTORY HEADER ---------- */
    /* Style the "CHAT HISTORY" label above the chat list */
    .history-header {
        margin-top: 1rem;        /* Space above header */
        margin-bottom: 0.5rem;   /* Space below header before items */
        font-size: 0.7rem;       /* Small uppercase text */
        letter-spacing: 0.08em;  /* Increased letter spacing for uppercase style */
        color: #8e8e93;         /* Light gray color */
        font-weight: 600;        /* Medium-bold weight */
    }

    /* ---------- CHAT HISTORY ITEMS ---------- */
    /* Style individual chat history buttons */
    .chat-item button {
        text-align: left !important;           /* Left-align text in buttons */
        justify-content: flex-start !important; /* Align content to left */
        background: transparent !important;     /* Transparent background */
        color: #c5c5d2 !important;             /* Light gray text */
    }

    /* Hover effect for chat history buttons */
    .chat-item button:hover {
        background-color: #1a1a1a !important;  /* Dark gray on hover */
        color: #ffffff !important;             /* White text on hover */
    }

    /* ---------- CHAT MESSAGES ---------- */
    /* Style chat message bubbles in main chat area */
    [data-testid="stChatMessage"] {
        background-color: #1a1a1a;      /* Dark gray message background */
        border: 1px solid #2d2d2d;      /* Subtle border */
        border-radius: 12px;            /* Rounded corners */
        padding: 12px 16px;             /* Internal spacing */
        margin-bottom: 12px;            /* Space between messages */
    }

    /* Style timestamp text below each message */
    .chat-timestamp {
        font-size: 10px;        /* Very small font for timestamps */
        color: #6e6e73;         /* Muted gray color */
        text-align: right;      /* Right-align timestamps */
        margin-top: 4px;        /* Small space above timestamp */
    }

    /* ---------- CHAT INPUT ---------- */
    /* Style the chat input bar at the bottom */
    .stChatInputContainer {
        max-width: 850px;           /* Limit width and center */
        margin: auto;               /* Center the input bar */
        background-color: #1a1a1a;  /* Dark gray background */
        border: 1px solid #4d4d4f;  /* Subtle border */
        border-radius: 12px;        /* Rounded corners */
    }

    </style>
    """,
    unsafe_allow_html=True  # Allow HTML/CSS injection (required for styling)
)

# ============================================================================
# SIDEBAR COMPONENT
# ============================================================================
# Create sidebar with brand, new chat button, and chat history
with st.sidebar:

    # Display brand name at top of sidebar
    # Uses custom CSS class "sidebar-brand" for styling
    st.markdown("<div class='sidebar-brand'>NutriLogic AI</div>", unsafe_allow_html=True)

    # New Chat button - creates a fresh conversation session
    if st.button("New Chat", use_container_width=True):
        # Generate new unique session ID using current timestamp
        st.session_state.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        # Clear all messages to start fresh conversation
        st.session_state.messages = []
        # Force Streamlit to rerun and update UI
        st.rerun()

    # Visual divider between New Chat button and chat history
    st.divider()

    # Chat History section header
    # Displays "CHAT HISTORY" label above the list of past conversations
    st.markdown("<div class='history-header'>CHAT HISTORY</div>", unsafe_allow_html=True)

    # Load all saved chat sessions from JSON file
    sessions = load_all_sessions()
    
    # If there are saved sessions, display them as clickable buttons
    if sessions:
        # Loop through sessions, sorted by ID (newest first)
        for sid in sorted(sessions.keys(), reverse=True):
            # Get the message history for this session
            history = sessions[sid]
            # Extract first user message to use as button label
            # If no user message found, default to "New Chat"
            label = next((m["content"] for m in history if m["role"] == "user"), "New Chat")
            # Truncate long labels to 25 characters for clean display
            label = (label[:25] + "...") if len(label) > 25 else label

            # Wrap button in div for CSS styling
            st.markdown("<div class='chat-item'>", unsafe_allow_html=True)
            # Create clickable button for this chat session
            if st.button(label, key=f"chat_{sid}", use_container_width=True):
                # When clicked, load this session's messages
                st.session_state.session_id = sid
                st.session_state.messages = history
                # Rerun to display the loaded conversation
                st.rerun()
            # Close the styling div
            st.markdown("</div>", unsafe_allow_html=True)

# ============================================================================
# MAIN PANEL ACTIONS
# ============================================================================
# Show delete button only if there are messages in current session
if st.session_state.messages:
    # Create two columns: 90% spacer, 10% for delete button
    _, col = st.columns([0.9, 0.1])
    with col:
        # Delete button to remove current chat session
        if st.button("Delete", use_container_width=True):
            # Remove session from JSON database
            delete_session(st.session_state.session_id)
            # Create new session ID for fresh start
            st.session_state.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
            # Clear all messages
            st.session_state.messages = []
            # Rerun to update UI
            st.rerun()

# ============================================================================
# MAIN CHAT AREA
# ============================================================================
# Display welcome screen if no messages, otherwise show conversation
if not st.session_state.messages:
    # Welcome screen with greeting and instructions
    st.markdown(
        """
        <div style="text-align:center; margin-top:15vh;">
            <h1>How can I help you eat better?</h1>
            <p style="color:#8e8e93; font-size:1.2rem;">
                Ask about meal plans, calories, or fitness goals.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
else:
    # Display all messages in the conversation (excluding system messages)
    for msg in st.session_state.messages:
        # Skip system messages - they're for AI context only, not user display
        if msg["role"] == "system":
            continue
        # Render message with appropriate styling (user vs assistant)
        with st.chat_message(msg["role"]):
            # Display message content as markdown (supports formatting)
            st.markdown(msg["content"])
            # Display timestamp below each message
            # Format: "HH:MM AM/PM" (e.g., "02:30 PM")
            st.markdown(
                f"<div class='chat-timestamp'>{datetime.now().strftime('%I:%M %p')}</div>",
                unsafe_allow_html=True
            )

# ============================================================================
# USER INPUT PROCESSING
# ============================================================================
# Check if user has entered a message in the chat input
if user_input := st.chat_input("Message NutriLogic AI..."):
    # If this is the first message in conversation, add system prompt
    # System prompt defines AI behavior and scope (nutrition-only)
    if not st.session_state.messages:
        st.session_state.messages.append(
            {"role": "system", "content": SYSTEM_PROMPT}
        )
    # Save user message to session state and JSON file
    add_message("user", user_input)
    # Force rerun to immediately display user message
    st.rerun()

# ============================================================================
# AI RESPONSE GENERATION
# ============================================================================
# Generate AI response if last message was from user
# This ensures we only respond when user has sent a message
if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
    # Display assistant message container
    with st.chat_message("assistant"):
        # Create empty placeholder for streaming text
        placeholder = st.empty()
        # Initialize empty string to accumulate response
        response_text = ""

        try:
            # Get streaming response from Groq API
            # Pass entire conversation history for context
            stream = get_response(st.session_state.messages)
            
            # Process each chunk of streaming response
            for chunk in stream:
                # Check if chunk contains text content
                if chunk.choices[0].delta.content:
                    # Append new content to accumulated response
                    response_text += chunk.choices[0].delta.content
                    # Update placeholder with current text + cursor
                    # Creates typewriter effect
                    placeholder.markdown(response_text + "▌")

            # After streaming completes, display final response (no cursor)
            placeholder.markdown(response_text)
            
            # Display timestamp below AI response
            st.markdown(
                f"<div class='chat-timestamp'>{datetime.now().strftime('%I:%M %p')}</div>",
                unsafe_allow_html=True
            )
            
            # Save AI response to session state and JSON file
            add_message("assistant", response_text)

        except Exception:
            # Display error message if API call fails
            st.error("There was an error connecting to the AI. Please try again.")
