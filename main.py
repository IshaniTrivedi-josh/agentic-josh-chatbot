import gradio as gr
from graphs.chatbot_graph import build_graph

# Load the LangGraph chatbot app
chatbot_app = build_graph()

# Define chatbot logic
def respond(message, history):
    try:
        # Run the message through the LangGraph
        result = chatbot_app.invoke({"query": message})
        answer = result.get("answer", "Sorry, I couldn't find a proper answer.")
        history.append((message, answer))
        return "", history
    except Exception as e:
        history.append((message, f"⚠️ Error: {str(e)}"))
        return "", history

# Define Gradio UI
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("## 🤖 Hi, I'm JoshBot!\nI'm here to help you learn about our company and job openings.")
    chatbot = gr.Chatbot(show_label=False)
    msg = gr.Textbox(placeholder="Ask about jobs or the company...", show_label=False)

    msg.submit(respond, inputs=[msg, chatbot], outputs=[msg, chatbot])

# Run the app
if __name__ == "__main__":
    demo.launch()
