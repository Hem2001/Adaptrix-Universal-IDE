from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from agent import refactor_whole_file 

class CodeRefactorHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)
        try:
            request_data = json.loads(post_data)
            code_to_refactor = request_data.get("code", "")
        except json.JSONDecodeError:
            self.send_error(400, "Invalid JSON payload")
            return

        refactored_json_str = refactor_whole_file(code_to_refactor)
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(refactored_json_str.encode('utf-8'))

    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()

        html_content = r"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AdaptriX | AI Code Guardian</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/themes/prism-tomorrow.min.css" rel="stylesheet" />
    <script src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/prism.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/components/prism-python.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/components/prism-javascript.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/components/prism-java.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/components/prism-cpp.min.js"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Fira+Code:wght@400;500&display=swap');
        body { font-family: 'Inter', sans-serif; background-color: #0b0f1a; color: #e2e8f0; overflow-x: hidden; }
        .code-font { font-family: 'Fira Code', monospace; white-space: pre !important; }
        .glass-card { background: rgba(17, 24, 39, 0.7); border: 1px solid rgba(255, 255, 255, 0.05); border-radius: 1rem; }
        .gradient-text { background: linear-gradient(90deg, #60a5fa, #a855f7); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        pre { margin: 0 !important; background: transparent !important; }
        .custom-scrollbar::-webkit-scrollbar { width: 6px; height: 6px; }
        .custom-scrollbar::-webkit-scrollbar-thumb { background: #1e293b; border-radius: 10px; }
        .btn-hover { transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1); }
        .btn-hover:hover { transform: translateY(-2px); }
    </style>
</head>
<body class="min-h-screen pb-10">
    <nav class="sticky top-0 z-50 bg-[#0b0f1a]/80 backdrop-blur-md border-b border-white/5 p-4 mb-8">
        <div class="max-w-7xl mx-auto flex justify-between items-center">
            <div class="flex items-center gap-3">
                <div class="bg-blue-600 p-2 rounded-lg"><i class="fas fa-shield-halved text-white"></i></div>
                <span class="text-lg font-bold uppercase tracking-tighter text-white">Adaptri<span class="gradient-text">X</span></span>
            </div>
            <div class="text-[10px] font-mono text-slate-500 bg-white/5 px-3 py-1 rounded-full uppercase italic">Universal IDE v5.5</div>
        </div>
    </nav>

    <main class="max-w-7xl mx-auto px-4 space-y-8">
        <div class="text-center py-6">
            <h1 class="text-4xl font-extrabold italic mb-2 tracking-tight text-white uppercase italic">Code <span class="gradient-text">Guardian</span></h1>
            <p class="text-slate-400 font-medium italic">Professional AI IDE Refactoring Engine</p>
        </div>

        <section id="dropZone" class="glass-card p-12 flex flex-col items-center border-2 border-dashed border-slate-800 cursor-pointer hover:border-blue-500 transition-all group">
            <div class="bg-blue-500/10 p-5 rounded-full mb-4 group-hover:scale-110 transition-transform">
                <i class="fas fa-plus-circle text-4xl text-blue-500"></i>
            </div>
            <p class="font-semibold italic text-lg text-white uppercase tracking-wider text-center">Upload Files<br><span class="text-xs text-slate-500 mt-1 font-normal uppercase italic">Python • JS • Java • C++</span></p>
            <input type="file" id="fileInput" class="hidden" multiple>
        </section>

        <div class="flex justify-center items-center gap-6 py-2">
            <div class="h-px bg-white/5 flex-grow"></div>
            <button onclick="openPasteModal()" class="btn-hover bg-white/5 hover:bg-white/10 border border-white/10 px-10 py-4 rounded-xl font-bold italic transition-all uppercase text-xs tracking-[0.2em] flex items-center gap-3">
                <i class="fas fa-paste text-blue-500"></i> Direct Paste Injection
            </button>
            <div class="h-px bg-white/5 flex-grow"></div>
        </div>

        <section id="fileListContainer" class="hidden glass-card p-6 border-blue-500/20">
            <div class="flex flex-col md:flex-row justify-between items-center gap-4 mb-6">
                <div class="flex flex-col">
                    <span class="text-sm font-bold italic text-slate-400 uppercase tracking-widest">Active Queue: <span id="fileCount" class="text-blue-500">0</span></span>
                    <p class="text-[10px] text-slate-600 uppercase mt-1 italic font-medium">Files staged for AI transformation:</p>
                </div>
                <button onclick="processAllFiles()" id="processBtn" class="bg-blue-600 hover:bg-blue-700 px-8 py-3 rounded-xl font-bold italic transition-all shadow-lg shadow-blue-900/40 uppercase tracking-tighter">🚀 Start Multi-Refactor</button>
            </div>
            
            <div id="fileQueue" class="flex flex-wrap gap-4 border-t border-white/5 pt-6"></div>
        </section>

        <section id="resultsArea" class="hidden space-y-10 pt-10 border-t border-white/5">
            <div id="resultsList" class="space-y-10"></div>
        </section>
    </main>

    <div id="pasteModal" class="hidden fixed inset-0 z-[100] bg-[#0b0f1a]/95 backdrop-blur-md flex items-center justify-center p-4">
        <div class="glass-card w-full max-w-2xl border-blue-500/30 shadow-2xl overflow-hidden">
            <div class="p-6 border-b border-white/5 flex justify-between items-center bg-blue-600/5">
                <h2 class="text-white font-bold italic uppercase tracking-widest text-sm">Snippet Injection</h2>
                <button onclick="closePasteModal()" class="text-slate-400 hover:text-white transition-colors"><i class="fas fa-times"></i></button>
            </div>
            <div class="p-6 space-y-4">
                <input type="text" id="virtualName" placeholder="Filename (e.g. logic.py, app.js)" 
                       class="w-full bg-black/40 border border-white/10 rounded-lg px-4 py-3 text-sm text-white focus:outline-none focus:border-blue-500 transition-all italic">
                <textarea id="pasteArea" placeholder="Paste your messy code here..." 
                          class="w-full h-64 bg-black/40 border border-white/10 rounded-lg px-4 py-3 text-xs text-emerald-400 code-font focus:outline-none focus:border-blue-500 transition-all custom-scrollbar"></textarea>
                <button onclick="injectCode()" class="w-full bg-blue-600 hover:bg-blue-700 py-4 rounded-xl font-bold italic uppercase tracking-widest transition-all">Add to Workspace</button>
            </div>
        </div>
    </div>

    <footer class="mt-20 py-8 border-t border-white/5 text-center">
        <p class="text-slate-500 text-xs tracking-widest uppercase italic">© 2026 AdaptriX AI. All Rights Reserved.</p>
        <p class="text-slate-400 text-sm font-bold mt-2 uppercase tracking-tighter italic">Created by: <span class="gradient-text">SAI HEMANTH W</span></p>
    </footer>

    <script>
        const fileInput = document.getElementById('fileInput');
        const dropZone = document.getElementById('dropZone');
        const fileQueue = document.getElementById('fileQueue');
        const fileListContainer = document.getElementById('fileListContainer');
        let filesArray = [];

        dropZone.addEventListener('click', () => fileInput.click());
        fileInput.addEventListener('change', (e) => handleFileSelection(e.target.files));

        function handleFileSelection(files) {
            Array.from(files).forEach(file => {
                const reader = new FileReader();
                reader.onload = (ev) => {
                    filesArray.push({ name: file.name, content: ev.target.result, id: Date.now() + Math.random() });
                    renderQueue();
                };
                reader.readAsText(file);
            });
        }

        function openPasteModal() { document.getElementById('pasteModal').classList.remove('hidden'); }
        function closePasteModal() { 
            document.getElementById('pasteModal').classList.add('hidden'); 
            document.getElementById('pasteArea').value = '';
            document.getElementById('virtualName').value = '';
        }
        
        function injectCode() {
            const content = document.getElementById('pasteArea').value;
            let name = document.getElementById('virtualName').value || "pasted_snippet.txt";
            if (content.trim()) {
                filesArray.push({ name: name, content: content, id: Date.now() + Math.random() });
                renderQueue();
                closePasteModal();
            }
        }

        // Updated RenderQueue to show names clearly
        function renderQueue() {
            fileListContainer.classList.toggle('hidden', filesArray.length === 0);
            document.getElementById('fileCount').innerText = filesArray.length;
            fileQueue.innerHTML = filesArray.map(f => `
                <div class="bg-[#1a2333] border border-blue-500/20 px-4 py-3 rounded-xl flex items-center gap-4 group hover:border-blue-500/50 transition-all">
                    <div class="w-10 h-10 rounded-lg bg-blue-600/10 flex items-center justify-center">
                        <i class="fas fa-file-code text-blue-500"></i>
                    </div>
                    <div class="flex flex-col">
                        <span class="text-[11px] text-white font-bold italic tracking-wide">${f.name}</span>
                        <span class="text-[9px] text-slate-500 uppercase font-bold">Ready to Refactor</span>
                    </div>
                    <button onclick="removeFileFromQueue(${f.id})" class="ml-4 text-slate-600 hover:text-red-500 transition-colors">
                        <i class="fas fa-times-circle"></i>
                    </button>
                </div>
            `).join('');
        }

        function removeFileFromQueue(id) {
            filesArray = filesArray.filter(f => f.id !== id);
            renderQueue();
        }

        async function processAllFiles() {
            const list = document.getElementById('resultsList');
            document.getElementById('resultsArea').classList.remove('hidden');
            list.innerHTML = '';

            filesArray.forEach(file => {
                const id = "f-" + Math.floor(file.id);
                list.innerHTML += `
                    <div id="${id}" class="glass-card overflow-hidden border-slate-800 mb-8 shadow-2xl">
                        <div class="bg-slate-900/50 p-4 border-b border-white/5 flex justify-between items-center">
                            <div>
                                <h3 class="font-bold italic text-sm text-white">${file.name}</h3>
                                <p id="st-${id}" class="text-[10px] font-bold uppercase text-blue-500 animate-pulse tracking-widest mt-0.5">Processing...</p>
                            </div>
                            <div id="actions-${id}" class="hidden flex gap-2">
                                <button onclick="download('${file.name}', '${id}')" class="p-2 hover:bg-white/5 rounded text-slate-400"><i class="fas fa-download text-xs"></i></button>
                                <button onclick="copyToClipboard('${id}')" class="p-2 hover:bg-white/5 rounded text-slate-400"><i class="fas fa-copy text-xs"></i></button>
                            </div>
                        </div>
                        <div id="sum-box-${id}" class="hidden px-6 py-4 bg-blue-500/5 border-b border-white/5">
                            <p id="sum-${id}" class="text-xs text-slate-300 leading-relaxed italic font-medium"></p>
                        </div>
                        <div class="grid grid-cols-1 md:grid-cols-2 h-[500px] bg-[#011627]">
                            <div class="overflow-auto border-r border-white/10 custom-scrollbar p-6">
                                <div class="text-[9px] uppercase font-bold text-slate-600 mb-4 tracking-tighter">Original Source</div>
                                <pre class="language-clike"><code>${file.content}</code></pre>
                            </div>
                            <div id="loader-container-${id}" class="flex flex-col items-center justify-center p-6 bg-black/20">
                                <i class="fas fa-microchip text-3xl text-blue-500 mb-4 animate-spin-slow"></i>
                                <p class="text-[10px] text-slate-500 uppercase font-bold tracking-widest">AI Refactoring Active...</p>
                            </div>
                            <div id="code-container-${id}" class="hidden overflow-auto custom-scrollbar p-6">
                                <div class="text-[9px] uppercase font-bold text-emerald-600 mb-4 tracking-tighter">Refactored Result</div>
                                <pre id="pre-${id}" class="language-clike"><code id="code-${id}" class="text-emerald-400"></code></pre>
                            </div>
                        </div>
                    </div>
                `;
            });

            for (const file of filesArray) {
                const id = "f-" + Math.floor(file.id);
                const st = document.getElementById(`st-${id}`);
                const controller = new AbortController();
                const timeoutId = setTimeout(() => controller.abort(), 60000);

                try {
                    const res = await fetch('/', { 
                        method: 'POST', 
                        signal: controller.signal,
                        body: JSON.stringify({ code: file.content }) 
                    });
                    clearTimeout(timeoutId);
                    const data = await res.json();
                    const json = typeof data === 'string' ? JSON.parse(data) : data;

                    document.getElementById(`loader-container-${id}`).classList.add('hidden');
                    document.getElementById(`code-container-${id}`).classList.remove('hidden');
                    document.getElementById(`actions-${id}`).classList.remove('hidden');

                    const codeEl = document.getElementById(`code-${id}`);
                    const lang = json.language ? json.language.toLowerCase() : 'python';
                    codeEl.textContent = json.refactored_code;
                    document.getElementById(`sum-${id}`).innerText = "✨ AI Analysis: " + json.summary;
                    document.getElementById(`sum-box-${id}`).classList.remove('hidden');
                    st.innerText = "Optimized: " + lang.toUpperCase();
                    st.classList.remove('animate-pulse');
                    st.className = "text-[10px] font-bold uppercase text-emerald-500 tracking-widest";
                    Prism.highlightElement(codeEl);
                } catch (e) {
                    st.innerText = "ERROR / TIMEOUT";
                    st.className = "text-[10px] font-bold uppercase text-red-500 tracking-widest";
                }
            }
        }

        function download(name, id) {
            const code = document.getElementById("code-"+id).textContent;
            const blob = new Blob([code], {type: 'text/plain'});
            const a = document.createElement('a');
            a.href = window.URL.createObjectURL(blob);
            a.download = 'fixed_' + name;
            a.click();
        }

        function copyToClipboard(id) {
            const code = document.getElementById("code-" + id).textContent;
            navigator.clipboard.writeText(code).then(() => {
                const st = document.getElementById("st-" + id);
                const oldText = st.innerText;
                st.innerText = "COPIED!";
                setTimeout(() => { st.innerText = oldText; }, 2000);
            });
        }
    </script>
</body>
</html>"""
        self.wfile.write(html_content.encode('utf-8'))

if __name__ == "__main__":
    server = HTTPServer(('localhost', 8000), CodeRefactorHandler)
    print("🚀 AdaptriX Universal live at http://localhost:8000")
    server.serve_forever()