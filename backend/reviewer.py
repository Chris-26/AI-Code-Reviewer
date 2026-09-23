import tkinter as tk
from ollama_client import review_code
from ollama_client import InputTooLargeError
import threading

root = tk.Tk()
root.title("AI Code Reviewer")
root.minsize(200, 200)
root.geometry("300x400+50+50")


def review():
    code = inputtxt.get("1.0", "end-1c")

    if code.strip() == "":
        errortxt.config(text="Please paste your code to be reviewed.")
    else:
        errortxt.config(text="")
        reviewbtn.config(state="disabled", text="Reviewing...")
        outputtxt.delete("1.0", "end-1c")
        review_thread = threading.Thread(target=ollama_call, args=(code,))
        review_thread.start()


def ollama_call(code):
    try:
        result = review_code(code)

        root.after(0, show_result, result)

    except Exception as e:
        root.after(0, show_error, e)


def show_result(result):
    outputtxt.insert("1.0", result)
    reset_review_button()


def show_error(e):
    match e:
        case FileNotFoundError():
            errortxt.config(text="Prompt file not found.")
        case ConnectionError():
            errortxt.config(
                text="Connection with Ollama server failed. Try again later."
            )
        case InputTooLargeError():
            errortxt.config(text="Input code is too large to process.")
        case _:
            errortxt.config(text="Something went wrong. Try again later.")
    reset_review_button()
    print(e)


def reset_review_button():
    reviewbtn.config(state="normal", text="Review")


tk.Label(root, text="=== AI Code Reviewer === \n").pack()

tk.Label(root, text="Paste your code beneath.").pack()
tk.Label(root, text="Type enter to submit the code.").pack()

errortxt = tk.Label(root, fg="red")

errortxt.pack()

inputtxt = tk.Text(root, height=5, width=52)

inputtxt.pack()

tk.Label(root, text="Review: ").pack()
outputtxt = tk.Text(root, height=5, width=52)

outputtxt.pack()

reviewbtn = tk.Button(root, text="Review", command=review)

reviewbtn.pack()

root.mainloop()
