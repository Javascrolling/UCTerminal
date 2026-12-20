# Startup
import random
import time
import threading
import queue
import gradio as gr
from ansi2html import Ansi2HTMLConverter

# Connects input() and print() to web terminal
input_queue = queue.Queue()
terminal_history = []
conv = Ansi2HTMLConverter(inline=True)

def web_print(*args, sep=" ", end="\n"):
    text = sep.join(str(a) for a in args) + end
    terminal_history.append(text)

def web_input(prompt=""):
    if prompt:
        terminal_history.append(prompt)
    val = input_queue.get()
    terminal_history.append(val + "\n")
    return val

def clear_output():
    terminal_history.clear()


def intro():
    web_print("\n\n\033[94m Welcome to UCTerminal, an open source project made by Ali Alaswad. Type ?HELP? to view a list of commands. Type rnvcode to run code.\033[0m")
    web_print("_________________________________________________________________________________________________________________________________________________")
    web_print(" ")
    web_print(" ")

code_lines = []
variables = {}

def run_saved_code():
    web_print("\n\n\033[94m--OUTPUT--\033[0m")
    for line in code_lines:
        if isinstance(line, tuple):
            command, *args = line
            if command == "math":
                operation, first, second = args
                if operation == "add":
                    web_print(">", int(first) + int(second))
                elif operation == "sub":
                    web_print(">", int(first) - int(second))
            elif command == "random":
                low, high = args
                web_print(">", random.randint(int(low), int(high)))
            elif command == "wait":
                time.sleep(float(args[0]))
        elif line in variables:
            web_print(variables[line])
        else:
            web_print(line)

#Just that one thing
def rp():
    rp_cmd = web_input("> ")

    if rp_cmd == "print":
        txt = web_input("> print: ")
        code_lines.append(txt)

    elif rp_cmd == "=":
        var_name = web_input("> Variable name: ")
        var_val = web_input("> Variable value: ")
        variables[var_name] = var_val

    elif rp_cmd == "rnvcode":
        run_saved_code()
    elif rp_cmd == "clearcode":
        code_lines.clear()
        web_print("\033[33m> SAVED PRINT LINES CLEARED \033[0m")

    elif rp_cmd == "#":
        web_input("> COMMENT: ")
    elif rp_cmd == "/clear":
        clear_output()
        code_lines.clear()
        time.sleep(0.1)
        intro()
    elif rp_cmd == "math":
        m = web_input("> OPERATION: ")
        if m == "add":
            a1 = web_input("> NUM 1: ")
            a2 = web_input("> NUM 2: ")
            code_lines.append(("math", m, a1, a2))
        elif m == "sub":
            s1 = web_input("> NUM 1: ")
            s2 = web_input("> NUM 2: ")
            code_lines.append(("math", m, s1, s2))
    elif rp_cmd == "random":
        low = web_input("> MIN: ")
        high = web_input("> MAX: ")
        code_lines.append(("random", low, high))
    elif rp_cmd == "wait":
        secs = web_input("> SECS: ")
        code_lines.append(("wait", secs))

    return rp_cmd

# Actual language
def rs():
    l = web_input("> ")

    if l == "print":
        txt = web_input("> print: ")
        code_lines.append(txt)

    elif l == "=":
        var_name = web_input("> Variable name: ")
        var_val = web_input("> Variable value: ")
        variables[var_name] = var_val

    elif l == "rnvcode":
        run_saved_code()
    elif l == "clearcode":
        code_lines.clear()
        web_print("\033[33m> Saved code cleared!\033[0m")

    elif l == "?HELP?":
        web_print("\033[32m> COMMAND LIST:\033[0m")
        web_print(" ")
        web_print("\033[32m> rnvcode : Runs code\033[0m")
        web_print("\033[32m> clearcode : Clears saved print lines. \033[0m")
        web_print("\033[32m> ?HELP? : Opens this command list. \033[0m")
        web_print("\033[32m> print : Displays text and values.\033[0m")
        web_print("\033[32m> = : Creates a variable with a name and a value.\033[0m")
        web_print("\033[32m> # : Creates a comment, which does not affect code- only viewed by user.\033[0m")
        web_print("\033[32m> /clear : Clears whole terminal.\033[0m")
        web_print("\033[32m> math : Adds or subtracts given values (enter add or sub for operation).\033[0m")
        web_print("\033[32m> random : Generates a random number within a given range.\033[0m")
        web_print("\033[32m> wait : Pauses for a given number of seconds- up to 1 hundredth of a second.\033[0m")
        web_print("\033[32m> query : Gets and saves input from user. \033[0m")
    elif l == "#":
        web_input("> COMMENT: ")
    elif l == "/clear":
        clear_output()
        time.sleep(0.1)
        intro()
    elif l == "math":
        m = web_input("> OPERATION: ")
        if m == "add":
            a1 = web_input("> NUM 1: ")
            a2 = web_input("> NUM 2: ")
            code_lines.append(("math", m, a1, a2))
        elif m == "sub":
            s1 = web_input("> NUM 1: ")
            s2 = web_input("> NUM 2: ")
            code_lines.append(("math", m, s1, s2))
    elif l == "random":
        low = web_input("> MIN: ")
        high = web_input("> MAX: ")
        code_lines.append(("random", low, high))
    elif l == "wait":
        secs = web_input("> SECS: ")
        code_lines.append(("wait", secs))
    elif l == "repeat":
        web_print("> INPUTED CODE WILL REPEAT")
        last_line = code_lines[-1] if code_lines else None
        rp()
        times = int(web_input("> TIMES: "))
        if code_lines and code_lines[-1] != last_line:
            repeated_text = code_lines[-1]
            for i in range(times - 1):
                code_lines.append(repeated_text)
    elif l == "query":
        var_name = web_input("> QUERY NAME: ")
        question = web_input("> QUERY: ")
        answer = web_input(f"> {question} ")
        variables[var_name] = answer

    else:
        web_print("\033[31m> INVALID SYNTAX \033[0m")

def run_terminal():
    intro()
    while True:
        try:
            rs()
        except Exception as e:
            web_print(f"\033[31m> ERROR: {e}\033[0m")

threading.Thread(target=run_terminal, daemon=True).start()

def render_screen():
    raw = "".join(terminal_history)
    html_body = conv.convert(raw, full=False)
    return f'<div id="term-box"><div style="width: 100%;">{html_body}</div></div>'

    

def send_command(user_text):
    input_queue.put(user_text)
    time.sleep(0.15)
    return render_screen(), ""

# Filler

fullscreen_css = """
html, body, gradio-app, .gradio-container {
    margin: 0 !important;
    padding: 0 !important;
    width: 100vw !important;
    max-width: 100vw !important;
    height: 100dvh !important;
    max-height: 100dvh !important;
    overflow: hidden !important;
    background: #0d0d0d !important;
}
.main, .wrap, .contain {
    padding: 0 !important;
    margin: 0 !important;
    gap: 0 !important;
    height: 100dvh !important;
    max-width: 100vw !important;
    display: flex !important;
    flex-direction: column !important;
}
#term-wrapper {
    flex: 1 1 auto !important;
    min-height: 0 !important;
    overflow: hidden !important;
    padding: 0 !important;
    margin: 0 !important;
}
#term-box {
    background: #0d0d0d;
    color: #f0f0f0;
    font-family: monospace;
    font-size: 14px;
    padding: 16px;
    height: 100%;
    overflow-y: auto;
    white-space: pre-wrap;
    box-sizing: border-box;
    display: flex;
    flex-direction: column-reverse;
}
#cmd-input {
    flex: 0 0 46px !important;
    height: 46px !important;
    padding: 0 !important;
    margin: 0 !important;
    border: none !important;
    border-top: 1px solid #333 !important;
    border-radius: 0 !important;
    background: #141414 !important;
}
#cmd-input textarea, #cmd-input input {
    background: #141414 !important;
    color: #ffffff !important;
    font-family: monospace !important;
    font-size: 14px !important;
    border: none !important;
    box-shadow: none !important;
    padding: 12px 16px !important;
    height: 46px !important;
    box-sizing: border-box !important;
}
footer {
    visibility: hidden !important;
    display: none !important;
}
"""

with gr.Blocks(css=fullscreen_css) as demo:
    screen = gr.HTML(value=render_screen, elem_id="term-wrapper")
    cmd_box = gr.Textbox(
        show_label=False,
        placeholder="",
        autofocus=True,
        container=False,
        elem_id="cmd-input"
    )
    cmd_box.submit(send_command, inputs=cmd_box, outputs=[screen, cmd_box])

demo.launch(server_name="0.0.0.0", server_port=10000)

