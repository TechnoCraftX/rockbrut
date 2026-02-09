<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>PyDirBrute - README</title>
  <style>
    body { font-family: Arial, sans-serif; background: #f9fafb; color: #111; margin: 40px; }
    h1 { color: #1f2937; }
    h2 { color: #2563eb; margin-top: 30px; }
    pre { background: #111827; color: #f9fafb; padding: 12px; border-radius: 6px; overflow-x: auto; }
    code { color: #2563eb; }
    ul { margin: 10px 0 0 20px; }
    li { margin: 6px 0; }
    .section { margin-bottom: 30px; }
    .footer { margin-top: 40px; font-size: 0.9em; color: #555; }
  </style>
</head>
<body>

  <h1>PyDirBrute</h1>
  <p>This tool performs website directory scanning and SSH brute force testing.</p>

  <div class="section">
    <h2>📥 Clone Repository</h2>
    <pre><code>git clone https://github.com/TechnoCraftX/pydirbrut.git</code></pre>
  </div>

  <div class="section">
    <h2>▶️ Run Tool</h2>
    <pre><code>python pydirbrut.py w     # Website mode
python pydirbrut.py ssh   # SSH mode</code></pre>
  </div>

  <div class="section">
    <h2>🌐 Website Mode</h2>
    <ul>
      <li>Provide a <code>File name</code> containing directory paths (e.g. <code>wordlist.txt</code>).</li>
      <li>Enter the <code>Website name</code> (e.g. <code>https://example.com/</code>).</li>
      <li>The tool will test each path and print results.</li>
    </ul>
    <pre><code>
File name: wordlist.txt
website name: https://example.com/
admin
login
dashboard
uploads
downloads
    </code></pre>
  </div>

  <div class="section">
    <h2>🔑 SSH Mode</h2>
    <ul>
      <li>Enter a <code>Port number</code> (default is 22 if left blank).</li>
      <li>Enter the <code>IP address</code> of the target server.</li>
      <li>Enter the <code>Username</code>.</li>
      <li>Provide a <code>Filename</code> containing the password wordlist.</li>
      <li>The tool will attempt each password until success or stop conditions.</li>
    </ul>
    <pre><code>
Enter port number or hit enter to default 22:
Enter ip:-192.168.0.105
Enter username:-testuser
Enter filename:password.txt
Wrong password pass123
Correct password secret123
    </code></pre>
  </div>

</body>
</html>