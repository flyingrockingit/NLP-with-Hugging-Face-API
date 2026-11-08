
import gradio as gr
from article import ARTICLES


categories = ["All Categories"]

for title, category, text in ARTICLES:
    if category not in categories:
        categories.append(category)


def search_article(query, category):

    if not query or not query.strip():
        return "⚠️ Please enter a keyword or phrase to search."

    query = query.strip().lower()
    keywords = query.split()
    results = []

    for title, article_category, text in ARTICLES:

        if category != "All Categories" and article_category != category:
            continue

        title_lower = title.lower()
        text_lower = text.lower()

        score = 0

        if query in title_lower:
            score += 5

        if query in text_lower:
            score += 3

        for word in keywords:
            if word in title_lower:
                score += 3

            if word in text_lower:
                score += 1

        if score > 0:
            results.append((score, title, article_category, text))

    if not results:
        return f"🔍 No articles found for '{query}'. Try another search!"

    results.sort(key=lambda item: item[0], reverse=True)

    output = f"## 📚 Found {len(results)} matching article(s)!\n\n"

    for score, title, article_category, text in results:
        output += f"### 📖 {title}\n\n"
        output += f"🏷️ Category: {article_category}\n\n"
        output += f"{text}\n\n"
        output += "---\n\n"

    return output


with gr.Blocks(
    theme=gr.themes.Soft(),
    title="Mini Search Engine"
) as demo:

    gr.Markdown("# 🔎 Mini Search Engine")

    gr.Markdown(
        "Welcome to your mini encyclopedia! 📚\n\n"
        "Search articles and filter them by category."
    )

    with gr.Row():

        search_input = gr.Textbox(
            label="🔍 Search Articles",
            placeholder="Try: Moon, Mars, women cricket...",
            scale=3
        )

        category_input = gr.Dropdown(
            choices=categories,
            value="All Categories",
            label="📂 Select Category",
            scale=2
        )

    with gr.Row():

        search_button = gr.Button(
            "🔎 Search",
            variant="primary"
        )

        clear_button = gr.Button("🧹 Clear")

    search_output = gr.Markdown()

    search_button.click(
        fn=search_article,
        inputs=[search_input, category_input],
        outputs=search_output
    )

    search_input.submit(
        fn=search_article,
        inputs=[search_input, category_input],
        outputs=search_output
    )

    clear_button.click(
        fn=lambda: ("", "All Categories", ""),
        inputs=None,
        outputs=[search_input, category_input, search_output]
    )


if __name__ == "__main__":
    demo.launch()
