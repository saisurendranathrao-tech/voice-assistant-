# ==========================================
# MERA - COMMANDS
# ==========================================

import webbrowser
import subprocess
import os
import datetime
import urllib.parse


# ==========================================
# GOOGLE SEARCH
# ==========================================

def google_search(query):

    query = query.strip()

    if not query:
        return "What should I search for?"

    encoded_query = urllib.parse.quote_plus(query)

    url = f"https://www.google.com/search?q={encoded_query}"

    webbrowser.open(url)

    return f"Searching Google for {query}."


# ==========================================
# YOUTUBE SEARCH
# ==========================================

def youtube_search(query):

    query = query.strip()

    if not query:
        return "What should I search for on YouTube?"

    encoded_query = urllib.parse.quote_plus(query)

    url = (
        "https://www.youtube.com/results?search_query="
        + encoded_query
    )

    webbrowser.open(url)

    return f"Searching YouTube for {query}."


# ==========================================
# GREETINGS
# ==========================================

def get_greeting(text):

    if text in [
        "hi",
        "hello",
        "hey",
        "hi mera",
        "hello mera",
        "hey mera"
    ]:

        return (
            "Hello! Nice to hear from you. "
            "How can I help you?"
        )


    if text in [
        "good morning",
        "good morning mera"
    ]:

        return (
            "Good morning! "
            "I hope you have a great day. "
            "How can I help you?"
        )


    if text in [
        "good afternoon",
        "good afternoon mera"
    ]:

        return (
            "Good afternoon! "
            "How is your day going? "
            "What can I do for you?"
        )


    if text in [
        "good evening",
        "good evening mera"
    ]:

        return (
            "Good evening! "
            "How are you doing? "
            "How can I help you?"
        )


    if text in [
        "good night",
        "good night mera"
    ]:

        return (
            "Good night! "
            "Have a wonderful night. "
            "Sleep well!"
        )


    if text in [
        "how are you",
        "how are you mera",
        "how are you doing",
        "how are you doing mera"
    ]:

        return (
            "I'm doing great! "
            "Thanks for asking. "
            "How can I help you?"
        )


    if text in [
        "thank you",
        "thanks",
        "thank you mera",
        "thanks mera"
    ]:

        return (
            "You're welcome! "
            "I'm always happy to help."
        )


    if text in [
        "who are you",
        "what are you",
        "what is mera",
        "who is mera"
    ]:

        return (
            "I am Mera, your personal command assistant. "
            "I can open applications, search the web, "
            "and perform different tasks for you."
        )


    return False


# ==========================================
# CLOSE APPLICATION
# ==========================================

def close_application(process_name, display_name):

    try:

        subprocess.run(
            [
                "taskkill",
                "/F",
                "/IM",
                process_name
            ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        return f"Closing {display_name}."

    except Exception:

        return f"I could not close {display_name}."


# ==========================================
# HELP
# ==========================================

def show_help():

    print("\n")
    print("=" * 60)
    print("                 🤖 MERA CAN DO")
    print("=" * 60)


    print("\n👋 GREETINGS")
    print("-" * 60)
    print("  • hi")
    print("  • hello")
    print("  • hey")
    print("  • good morning")
    print("  • good afternoon")
    print("  • good evening")
    print("  • good night")
    print("  • how are you")
    print("  • thank you")
    print("  • who are you")


    print("\n🖥️ APPLICATIONS")
    print("-" * 60)
    print("  • open chrome")
    print("  • open notepad")
    print("  • open calculator")
    print("  • open file explorer")
    print("  • open vs code")


    print("\n❌ CLOSE APPLICATIONS")
    print("-" * 60)
    print("  • close chrome")
    print("  • close notepad")
    print("  • close calculator")
    print("  • close file explorer")
    print("  • close vs code")


    print("\n🌐 WEBSITES")
    print("-" * 60)
    print("  • open google")
    print("  • open youtube")
    print("  • open github")


    print("\n🔎 GOOGLE SEARCH")
    print("-" * 60)
    print("  • search for <something>")
    print("  • google search <something>")
    print("  • search google for <something>")


    print("\n▶️ YOUTUBE SEARCH")
    print("-" * 60)
    print("  • youtube search <something>")


    print("\n🕐 INFORMATION")
    print("-" * 60)
    print("  • what time is it")
    print("  • what date is it")


    print("\n🤖 MERA")
    print("-" * 60)
    print("  • help")
    print("  • exit")
    print("  • quit")
    print("  • stop")


    print("\n" + "=" * 60)
    print()


# ==========================================
# MAIN COMMAND EXECUTOR
# ==========================================

def execute_command(text):

    text = text.lower().strip()


    # ======================================
    # GREETINGS
    # ======================================

    greeting = get_greeting(text)

    if greeting:

        return greeting


    # ======================================
    # HELP
    # ======================================

    if text in [
        "help",
        "what can you do",
        "what can mera do"
    ]:

        show_help()

        return (
            "I can open and close applications, "
            "open websites, search Google and YouTube, "
            "and perform several other commands."
        )


    # ======================================
    # EXIT
    # ======================================

    if text in [
        "exit",
        "quit",
        "stop",
        "goodbye",
        "shutdown mera"
    ]:

        return "EXIT"


    # ======================================
    # TIME
    # ======================================

    if (
        "what time" in text
        or "current time" in text
        or text == "time"
    ):

        current_time = datetime.datetime.now().strftime(
            "%I:%M %p"
        )

        return f"The current time is {current_time}."


    # ======================================
    # DATE
    # ======================================

    if (
        "what date" in text
        or "today's date" in text
        or "today date" in text
    ):

        today = datetime.datetime.now().strftime(
            "%B %d, %Y"
        )

        return f"Today's date is {today}."


    # ======================================
    # CLOSE CHROME
    # ======================================

    if text in [
        "close chrome",
        "close google chrome",
        "exit chrome"
    ]:

        return close_application(
            "chrome.exe",
            "Chrome"
        )


    # ======================================
    # CLOSE NOTEPAD
    # ======================================

    if text in [
        "close notepad",
        "exit notepad"
    ]:

        return close_application(
            "notepad.exe",
            "Notepad"
        )


    # ======================================
    # CLOSE CALCULATOR
    # ======================================

    if text in [
        "close calculator",
        "close calc",
        "exit calculator"
    ]:

        return close_application(
            "CalculatorApp.exe",
            "Calculator"
        )


    # ======================================
    # CLOSE FILE EXPLORER
    # ======================================

    if text in [
        "close file explorer",
        "close explorer",
        "exit file explorer"
    ]:

        return close_application(
            "explorer.exe",
            "File Explorer"
        )


    # ======================================
    # CLOSE VS CODE
    # ======================================

    if text in [
        "close vs code",
        "close vscode",
        "exit vs code"
    ]:

        return close_application(
            "Code.exe",
            "Visual Studio Code"
        )


    # ======================================
    # CLOSE GOOGLE
    # ======================================

    if text in [
        "close google",
        "close google website"
    ]:

        return close_application(
            "chrome.exe",
            "Google"
        )


    # ======================================
    # CLOSE YOUTUBE
    # ======================================

    if text in [
        "close youtube",
        "close youtube website"
    ]:

        return close_application(
            "chrome.exe",
            "YouTube"
        )


    # ======================================
    # CLOSE GITHUB
    # ======================================

    if text in [
        "close github",
        "close github website"
    ]:

        return close_application(
            "chrome.exe",
            "GitHub"
        )


    # ======================================
    # OPEN GOOGLE
    # ======================================

    if text in [
        "open google",
        "launch google"
    ]:

        webbrowser.open(
            "https://www.google.com"
        )

        return "Opening Google."


    # ======================================
    # OPEN YOUTUBE
    # ======================================

    if text in [
        "open youtube",
        "launch youtube"
    ]:

        webbrowser.open(
            "https://www.youtube.com"
        )

        return "Opening YouTube."


    # ======================================
    # OPEN GITHUB
    # ======================================

    if text in [
        "open github",
        "launch github"
    ]:

        webbrowser.open(
            "https://github.com"
        )

        return "Opening GitHub."


    # ======================================
    # GOOGLE SEARCH
    # ======================================

    if text.startswith("search for "):

        query = text.replace(
            "search for ",
            "",
            1
        ).strip()

        return google_search(query)


    if text.startswith("google search "):

        query = text.replace(
            "google search ",
            "",
            1
        ).strip()

        return google_search(query)


    if text.startswith("search google for "):

        query = text.replace(
            "search google for ",
            "",
            1
        ).strip()

        return google_search(query)


    # ======================================
    # YOUTUBE SEARCH
    # ======================================

    if text.startswith("youtube search "):

        query = text.replace(
            "youtube search ",
            "",
            1
        ).strip()

        return youtube_search(query)


    # ======================================
    # OPEN CHROME
    # ======================================

    if (
        "open chrome" in text
        or "launch chrome" in text
    ):

        chrome_paths = [

            r"C:\Program Files\Google\Chrome\Application\chrome.exe",

            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",

            os.path.expandvars(
                r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"
            )
        ]


        for path in chrome_paths:

            if os.path.exists(path):

                subprocess.Popen([path])

                return "Opening Chrome."


        return "I could not find Google Chrome."


    # ======================================
    # OPEN NOTEPAD
    # ======================================

    if (
        "open notepad" in text
        or "launch notepad" in text
    ):

        subprocess.Popen(
            "notepad.exe"
        )

        return "Opening Notepad."


    # ======================================
    # OPEN CALCULATOR
    # ======================================

    if (
        "open calculator" in text
        or "open calc" in text
        or "launch calculator" in text
    ):

        subprocess.Popen(
            "calc.exe"
        )

        return "Opening Calculator."


    # ======================================
    # OPEN FILE EXPLORER
    # ======================================

    if (
        "open file explorer" in text
        or "open explorer" in text
        or "launch file explorer" in text
    ):

        subprocess.Popen(
            "explorer.exe"
        )

        return "Opening File Explorer."


    # ======================================
    # OPEN VS CODE
    # ======================================

    if (
        "open vs code" in text
        or "open vscode" in text
        or "launch vs code" in text
    ):

        try:

            subprocess.Popen(
                "code",
                shell=True
            )

            return "Opening Visual Studio Code."

        except Exception:

            return "I could not open Visual Studio Code."


    # ======================================
    # UNKNOWN COMMAND
    # ======================================

    return False

