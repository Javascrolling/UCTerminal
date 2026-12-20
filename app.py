import os
import random
import time
import threading
import queue
import gradio as gr
from ansi2html import Ansi2HTMLConverter

conv = Ansi2HTMLConverter(inline=True)

class TerminalSession:
    def __init__(self):
        self.input_queue = queue.Queue()
        self.terminal_history = []
        self.code_lines = []
        self.variables = {}
        threading.Thread(target=self.run_terminal, daemon=True).start()

    def web_print(self, *args, sep=" ", end="\n"):
        text = sep.join(str(a) for a in args) + end
        self.terminal_history.append(text)

    def web_input(self, prompt=""):
        if prompt:
            self.terminal_history.append(prompt)
        val = self.input_queue.get()
        self.terminal_history.append(val + "\n")
        return val

    def clear_output(self):
        self.terminal_history.clear()

    # --- YOUR EXACT UCTERMINAL LANGUAGE ---
    def intro(self):
        self.web_print("\n\n\033[94m Welcome to UCTerminal, an open source project made by Ali Alaswad. Type ?HELP? to view a list of commands. Type rnvcode to run code.\033[0m")
        self.web_print("_________________________________________________________________________________________________________________________________________________")
        self.web_print(" ")
        self.web_print(" ")

    def rp(self):
        rp_cmd = self.web_input("> ")

        if rp_cmd == "print":
            txt = self.web_input("> print: ")
            self.code_lines.append(txt)

        elif rp_cmd == "=":
            var_name = self.web_input("> Variable name: ")
            var_val = self.web_input("> Variable value: ")
            self.variables[var_name] = var_val

        elif rp_cmd == "rnvcode":
            self.web_print("\n\n\033[94m--OUTPUT--\033[0m")
            for line in self.code_lines:
                if line in self.variables:
                    self.web_print(self.variables[line])
                else:
                    self.web_print(line)
        elif rp_cmd == "clearcode":
            self.code_lines.clear()
            self.web_print("\033[33m> Saved code cleared!\033[0m")

        elif rp_cmd == "#":
            self.web_input("> COMMENT: ")
        elif rp_cmd == "/clear":
            self.clear_output()
            time.sleep(0.1)
            self.intro()
        elif rp_cmd == "math":
            m = self.web_input("> OPERATION: ")
            if m == "add":
                a1 = int(self.web_input("> NUM 1: "))
                a2 = int(self.web_input("> NUM 2: "))
                self.web_print(">", (a1 + a2))
            elif m == "sub":
                s1 = int(self.web_input("> NUM 1: "))
                s2 = int(self.web_input("> NUM 2: "))
                self.web_print(">", (s1 - s2))
        elif rp_cmd == "random":
            low = int(self.web_input("> MIN: "))
            high = int(self.web_input("> MAX: "))
            self.web_print(">", random.randint(low, high))
        elif rp_cmd == "wait":
            secs = float(self.web_input("> SECS: "))
            time.sleep(secs)

        return rp_cmd

    def rs(self):
        l = self.web_input("> ")

        if l == "print":
            txt = self.web_input("> print: ")
            self.code_lines.append(txt)

        elif l == "=":
            var_name = self.web_input("> Variable name: ")
            var_val = self.web_input("> Variable value: ")
            self.variables[var_name] = var_val

        elif l == "rnvcode":
            self.web_print("\n\n\033[94m--OUTPUT--\033[0m")
            for line in self.code_lines:
                if line in self.variables:
                    self.web_print(self.variables[line])
                else:
                    self.web_print(line)
        elif l == "clearcode":
            self.code_lines.clear()
            self.web_print("\033[33m> Saved code cleared!\033[0m")

        elif l == "?HELP?":
            self.web_print("\033[32m> COMMAND LIST:\033[0m")
            self.web_print(" ")
            self.web_print("\033[32m> rnvcode : Runs code\033[0m")
            self.web_print("\033[32m> clearcode : Clears saved print lines. \033[0m")
            self.web_print("\033[32m> ?HELP? : Opens this command list. \033[0m")
            self.web_print("\033[32m> print : Displays text and values.\033[0m")
            self.web_print("\033[32m> = : Creates a variable with a name and a value.\033[0m")
            self.web_print("\033[32m> # : Creates a comment, which does not affect code- only viewed by user.\033[0m")
            self.web_print("\033[32m> /clear : Clears whole terminal.\033[0m")
            self.web_print("\033[32m> math : Adds or subtracts given values (enter add or sub for operation).\033[0m")
            self.web_print("\033[32m> random : Generates a random number within a given range.\033[0m")
            self.web_print("\033[32m> wait : Pauses for a given number of seconds- up to 1 hundredth of a second.\033[0m")
            self.web_print("\033[32m> query : Gets and saves input from user. \033[0m")
        elif l == "#":
            self.web_input("> COMMENT: ")
        elif l == "/clear":
            self.clear_output()
            time.sleep(0.1)
            self.intro()
        elif l == "math":
            m = self.web_input("> OPERATION: ")
            if m == "add":
                a1 = int(self.web_input("> NUM 1: "))
                a2 = int(self.web_input("> NUM 2: "))
                self.web_print(">", (a1 + a2))
            elif m == "sub":
                s1 = int(self.web_input("> NUM 1: "))
                s2 = int(self.web_input("> NUM 2: "))
                self.web_print(">", (s1 - s2))
        elif l == "random":
            low = int(self.web_input("> MIN: "))
            high = int(self.web_input("> MAX: "))
            self.web_print(">", random.randint(low, high))
        elif l == "wait":
            secs = float(self.web_input("> SECS: "))
            time.sleep(secs)
        elif l == "repeat":
            self.web_print("> INPUTED CODE WILL REPEAT")
            last_line = self.code_lines[-1] if self.code_lines else None
            self.rp()
            times = int(self.web_input("> TIMES: "))
            if self.code_lines and self.code_lines[-1] != last_line:
                repeated_text = self.code_lines[-1]
                for i in range(times - 1):
                    self.code_lines.append(repeated_text)
        elif l == "query":
            var_name = self.web_input("> QUERY NAME: ")
            question = self.web_input("> QUERY: ")
            answer = self.web_input(f"> {question} ")
            self.variables[var_name] = answer

        else:
            self.web_print("\033[31m> INVALID SYNTAX \033[0m")

    def run_terminal(self):
        self.intro()
        while True:
            try:
                self.rs()
            except Exception as e:
                self.web_print(f"\033[31m> ERROR: {e}\033[0m")

    def render_html(self):
        raw = "".join(self.terminal_history)
        html_body = conv.convert(raw, full=False)
        return f'<div id="term-box"><div style="width: 100%;">{html_body}</div></div>'

# --- GRADIO SESSION HANDLERS ---
def init_session():
    session = TerminalSession()
    time.sleep(0.1)  # Wait for intro banner to print
    return session, session.render_html()

def send_command(user_text, session):
    if session is None:
        session = TerminalSession()
        time.sleep(0.1)
    session.input_queue.put(user_text)
    time.sleep(0.15)
    return session, session.render_html(), ""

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
    user_session = gr.State(value=None)
    screen = gr.HTML(elem_id="term-wrapper")
    cmd_box = gr.Textbox(
        show_label=False,
        placeholder="",
        autofocus=True,
        container=False,
        elem_id="cmd-input"
    )
    
    # Creates a brand-new private terminal every time a tab loads or refreshes!
    demo.load(init_session, outputs=[user_session, screen])
    cmd_box.submit(send_command, inputs=[cmd_box, user_session], outputs=[user_session, screen, cmd_box])

demo.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 10000)))
