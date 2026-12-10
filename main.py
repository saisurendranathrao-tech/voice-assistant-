from speech import listen, speak
from commands import execute_command


def main():

    print("=" * 50)
    print("             MERA ASSISTANT")
    print("=" * 50)

    speak("Hello. I am Mera. How can I help you?")

    while True:

        text = listen()

        if not text:
            continue

        result = execute_command(text)

        if result == "EXIT":

            speak("Goodbye.")

            break

        if result:

            speak(result)

        else:

            speak("I don't know that command yet.")


if __name__ == "__main__":
    main()