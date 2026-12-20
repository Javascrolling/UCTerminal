import os, json, base64, random, time, threading, queue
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
        self.terminal_history.append(sep.join(str(a) for a in args) + end)

    def web_input(self, prompt=""):
        if prompt:
            self.terminal_history.append(prompt)
        val = self.input_queue.get()
        self.terminal_history.append(val + "\n")
        return val

    def clear_output(self):
        self.terminal_history.clear()

    def intro(self):
        self.web_print("\n\n\033[94m Welcome to UCTerminal, an open source project made by Ali Alaswad. Type ?HELP? to view a list of commands. Type rnvcode to run code.\033[0m")
        self.web_print("_________________________________________________________________________________________________________________________________________________\n \n ")

    def rp(self):
        rp_cmd = self.web_input("> ")
        if rp_cmd == "print":
            self.code_lines.append(self.web_input("> print: "))
        elif rp_cmd == "=":
            var_name = self.web_input("> Variable name: ")
            self.variables[var_name] = self.web_input("> Variable value: ")
        elif rp_cmd == "rnvcode":
            self.web_print("\n\n\033[94m--OUTPUT--\033[0m")
            for line in self.code_lines:
                self.web_print(self.variables.get(line, line))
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
                self.web_print(">", int(self.web_input("> NUM 1: ")) + int(self.web_input("> NUM 2: ")))
            elif m == "sub":
                self.web_print(">", int(self.web_input("> NUM 1: ")) - int(self.web_input("> NUM 2: ")))
        elif rp_cmd == "random":
            self.web_print(">", random.randint(int(self.web_input("> MIN: ")), int(self.web_input("> MAX: "))))
        elif rp_cmd == "wait":
            time.sleep(float(self.web_input("> SECS: ")))
        return rp_cmd

    def rs(self):
        l = self.web_input("> ")
        if l == "print":
            self.code_lines.append(self.web_input("> print: "))
        elif l == "=":
            var_name = self.web_input("> Variable name: ")
            self.variables[var_name] = self.web_input("> Variable value: ")
        elif l == "rnvcode":
            self.web_print("\n\n\033[94m--OUTPUT--\033[0m")
            for line in self.code_lines:
                self.web_print(self.variables.get(line, line))
        elif l == "clearcode":
            self.code_lines.clear()
            self.web_print("\033[33m> Saved code cleared!\033[0m")
        elif l == "?HELP?":
            self.web_print("\033[32m> COMMAND LIST:\033[0m\n \n\033[32m> rnvcode : Runs code\033[0m\n\033[32m> clearcode : Clears saved print lines. \033[0m\n\033[32m> ?HELP? : Opens this command list. \033[0m\n\033[32m> print : Displays text and values.\033[0m\n\033[32m> = : Creates a variable with a name and a value.\033[0m\n\033[32m> # : Creates a comment, which does not affect code- only viewed by user.\033[0m\n\033[32m> /clear : Clears whole terminal.\033[0m\n\033[32m> math : Adds or subtracts given values (enter add or sub for operation).\033[0m\n\033[32m> random : Generates a random number within a given range.\033[0m\n\033[32m> wait : Pauses for a given number of seconds- up to 1 hundredth of a second.\033[0m\n\033[32m> query : Gets and saves input from user. \033[0m\n\033[32m> share : Generates a shareable code for your saved program. \033[0m\n\033[32m> load : Loads a shared program code. \033[0m")
        elif l == "#":
            self.web_input("> COMMENT: ")
        elif l == "/clear":
            self.clear_output()
            time.sleep(0.1)
            self.intro()
        elif l == "math":
            m = self.web_input("> OPERATION: ")
            if m == "add":
                self.web_print(">", int(self.web_input("> NUM 1: ")) + int(self.web_input("> NUM 2: ")))
            elif m == "sub":
                self.web_print(">", int(self.web_input("> NUM 1: ")) - int(self.web_input("> NUM 2: ")))
        elif l == "random":
            self.web_print(">", random.randint(int(self.web_input("> MIN: ")), int(self.web_input("> MAX: "))))
        elif l == "wait":
            time.sleep(float(self.web_input("> SECS: ")))
        elif l == "repeat":
            self.web_print("> INPUTED CODE WILL REPEAT")
            last_line = self.code_lines[-1] if self.code_lines else None
            self.rp()
            times = int(self.web_input("> TIMES: "))
            if self.code_lines and self.code_lines[-1] != last_line:
                self.code_lines.extend([self.code_lines[-1]] * (times - 1))
        elif l == "query":
            var_name = self.web_input("> QUERY NAME: ")
            question = self.web_input("> QUERY: ")
            self.variables[var_name] = self.web_input(f"> {question} ")
        elif l == "share":
            if not self.code_lines and not self.variables:
                self.web_print("\033[33m> Nothing to share! Write some code first.\033[0m")
            else:
                encoded = base64.urlsafe_b64encode(json.dumps({"c": self.code_lines, "v": self.variables}).encode()).decode()
                self.web_print(f"\033[94m> SHARE CODE (Copy and send this to a friend):\033[0m\nUCT-{encoded}")
        elif l == "load":
            raw_code = self.web_input("> PASTE SHARE CODE: ").strip().removeprefix("UCT-")
            try:
                data = json.loads(base64.urlsafe_b64decode(raw_code.encode()).decode())
                self.code_lines = data.get("c", [])
                self.variables = data.get("v", {})
                self.web_print("\033[32m> Program loaded! Type rnvcode to run it.\033[0m")
            except Exception:
                self.web_print("\033[31m> INVALID SHARE CODE \033[0m")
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
        return f'<div id="term-box"><div style="width:100%;">{conv.convert("".join(self.terminal_history), full=False)}</div></div>'

def init_session():
    session = TerminalSession()
    time.sleep(0.1)
    return session, session.render_html()

def send_command(user_text, session):
    if session is None:
        session = TerminalSession()
        time.sleep(0.1)
    session.input_queue.put(user_text)
    time.sleep(0.15)
    return session, session.render_html(), ""

fullscreen_css = '''
html, body, gradio-app, .gradio-container { margin:0!important; padding:0!important; width:100vw!important; max-width:100vw!important; height:100dvh!important; max-height:100dvh!important; overflow:hidden!important; background:#0d0d0d!important; }
.main, .wrap, .contain { padding:0!important; margin:0!important; gap:0!important; height:100dvh!important; max-width:100vw!important; display:flex!important; flex-direction:column!important; background:#0d0d0d!important; }
#term-wrapper { flex:1 1 auto!important; min-height:0!important; overflow:hidden!important; padding:0!important; margin:0!important; background:#0d0d0d!important; }
#term-box { background:#0d0d0d; color:#f0f0f0; font-family:monospace; font-size:14px; padding:16px 16px 4px 16px; height:100%; overflow-y:auto; white-space:pre-wrap; word-break:break-all; box-sizing:border-box; display:flex; flex-direction:column-reverse; }
#cmd-input { flex:0 0 42px!important; height:42px!important; padding:0!important; margin:0!important; border:none!important; outline:none!important; box-shadow:none!important; border-radius:0!important; background:#0d0d0d!important; }
#cmd-input textarea, #cmd-input input { background:#0d0d0d!important; color:#f0f0f0!important; caret-color:#f0f0f0!important; font-family:monospace!important; font-size:14px!important; border:none!important; outline:none!important; box-shadow:none!important; padding:4px 16px 16px 16px!important; height:42px!important; box-sizing:border-box!important; }
footer { visibility:hidden!important; display:none!important; }
'''

with gr.Blocks(css=fullscreen_css) as demo:
    user_session = gr.State(value=None)
    screen = gr.HTML(elem_id="term-wrapper")
    cmd_box = gr.Textbox(show_label=False, placeholder="", autofocus=True, container=False, elem_id="cmd-input")
    demo.load(init_session, outputs=[user_session, screen])
    cmd_box.submit(send_command, inputs=[cmd_box, user_session], outputs=[user_session, screen, cmd_box])

demo.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 10000)))
