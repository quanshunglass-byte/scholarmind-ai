SCHOLARMIND AI — ULTIMATE EDITION, V2.1
Research & Teaching Assistant | Developed by Md Rifat Hossain

QUICK START (Windows 10/11)
1. Extract the whole ZIP to its own folder; V1 is not overwritten.
2. Install Python 3.10 or newer if needed (https://www.python.org/downloads/).
3. Double-click Start_ScholarMind.bat; keep the console open. This is a local browser-based application, not a compiled EXE. Ctrl+C stops it.
4. Optional: run Install_Extras.bat to install PDF text extraction and Word/PowerPoint export packages. This downloads Python packages from the internet. It does not install an AI model.
5. In Settings, enter the full chat-completions endpoint, model ID, and key (if required) of a provider you have approved. Remote HTTPS and local HTTP loopback are supported. Use a model that accepts image_url content for picture tasks. Settings are not persisted, and no existing keys, .env or Hermes configuration are read or changed.
6. Deep reasoning uses three calls to the SAME selected model: primary solution, separate reviewer solution, and synthesis. Uncheck it to use one call. Provider rates, costs, and context limits apply; the app has no subscription of its own. A second pass is not proof of correctness.
7. Image solver: upload up to six PNG/JPEG/WebP images (12 MB each, about 16 MB combined) and request answers with reasoning. For image grading upload the question, student work and marking key; identify each in your prompt. Verify the transcription and marks yourself. No local OCR engine is bundled.
8. Answer checker: offline comparison of numbered typed answers (1. B etc.). Equal marks; subjective differences are marked for review. CSV export.
9. Find papers: search public Crossref metadata; verify sources and read the full papers before citing. For model-assisted research, enter optional Crossref search terms above the composer. Only search terms go to Crossref; retrieved metadata is supplied to the model. It is not full-text search and cannot guarantee that model citations are correct.
10. Knowledge library: explicitly save notes or chat transcripts, reopen or delete them. Notes are stored unencrypted in %LOCALAPPDATA%\ScholarMindAI\workspace.sqlite3 (or a folder under the home directory on other platforms). 'Use local library' retrieves up to five keyword-matching notes and sends excerpts to the selected model. Avoid sensitive records. Library context is opt-in; no automatic upload. Chat sessions themselves are not autosaved.
11. Data analysis: choose Data analysis and upload a UTF-8 CSV. Descriptive numeric statistics are calculated locally. No model needed. For AI interpretation, copy the result into a chat. No inferential statistics or XLSX analysis yet.
12. Document analyzer extracts TXT/CSV/MD/DOCX and, with optional pypdf, text-based PDFs (first 50 pages, up to 60,000 characters). Scanned pages require separate image upload. AI summaries require a model.
13. Each AI response offers Copy, Word, PowerPoint and Save note. Word and PowerPoint require optional dependencies. PowerPoint output is basic slides generated from the response; review layout before use. TXT and CSV export do not require dependencies.
14. Remote models receive prompts, recent chat history and selected attachments/context. Remove student names and private data; obtain institutional permission. API keys remain in tab memory and are used only for the configured endpoint. Do not expose the local server to other devices.
15. Chinese/English interface and light/dark appearance. Some messages are English-only. No affiliation with OpenAI or ChatGPT.

LIMITATIONS / TESTING
Core local logic and mock AI workflow tests are included in test_app.py. Run: python -m unittest test_app -v. Live model capability, actual image recognition, Crossref internet access and real Windows execution are not verified here. AI output can be incorrect, even with review. File limits and timeouts protect reliability. No unrestricted computing or guarantee of superiority to other models. No provider is bundled.

中文快速开始
解压 ZIP 文件，安装 Python 3.10 或更高版本，双击 Start_ScholarMind.bat 启动。可选运行 Install_Extras.bat 安装 PDF、Word、PowerPoint 支持。程序未预设 AI 服务商、模型或 API 密钥；请在设置中配置已获批准的模型。图片解题和批改需要支持视觉的模型。深度推理使用同一模型三次调用，可能增加费用，不能保证正确。离线答案批改、CSV 统计及知识库无需 AI 模型。知识库在本地未加密保存，启用后匹配笔记将发送给选定模型。请勿上传未经授权的学生个人信息，教师应复核所有答案、引用和评分。文献检索使用 Crossref 元数据，并非全文。程序是本地浏览器应用，不是独立 EXE 安装包。

Additional test: HTTP server GET and grading POST passed. JavaScript syntax checked with Node. Browser visual/end-to-end test blocked by environment policy; not verified.

V2.1 BRANDING UPDATE
The approved logo is integrated in the sidebar, welcome screen, assistant messages and browser favicon. The full transparent original and Windows ICO are in assets/. Existing AI and research functionality is unchanged. To use the ICO on a Windows desktop shortcut, right-click the shortcut, open Properties > Shortcut > Change Icon, and select assets\scholarmind.ico.
