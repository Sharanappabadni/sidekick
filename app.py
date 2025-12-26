import gradio as gr
from ui.handlers import process_message, reset
from utils.thread import make_thread_id

with gr.Blocks() as demo:
    demo.theme = gr.themes.Default(primary_hue="emerald")

    gr.Markdown("## 🧠 Sidekick Personal Co-worker")

    thread = gr.State(make_thread_id())

    chatbot = gr.Chatbot(label="Sidekick", height=300)

    message = gr.Textbox(
        placeholder="Your request to your sidekick",
        show_label=False
    )

    success_criteria = gr.Textbox(
        placeholder="What are your success criteria?",
        show_label=False
    )

    with gr.Row():
        reset_btn = gr.Button("Reset", variant="stop")
        go_btn = gr.Button("Go!", variant="primary")

    message.submit(process_message, [message, success_criteria, chatbot, thread], chatbot)
    go_btn.click(process_message, [message, success_criteria, chatbot, thread], chatbot)
    reset_btn.click(reset, [], [message, success_criteria, chatbot, thread])

demo.launch()
