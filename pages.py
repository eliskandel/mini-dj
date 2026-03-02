def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>ELISERVER | Home</title>
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;700;900&display=swap');
            
            body {
                margin: 0;
                padding: 0;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                background: radial-gradient(circle at top right, #1e1e2f, #0f0f1a);
                font-family: 'Inter', sans-serif;
                color: #ffffff;
                overflow: hidden;
            }

            .container {
                text-align: center;
                padding: 3rem;
                background: rgba(255, 255, 255, 0.03);
                backdrop-filter: blur(15px);
                border-radius: 24px;
                border: 1px solid rgba(255, 255, 255, 0.1);
                box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
                animation: fadeIn 1.2s ease-out;
            }

            h1 {
                font-size: 4rem;
                font-weight: 900;
                letter-spacing: -2px;
                margin: 0;
                background: linear-gradient(to right, #00dbde, #fc00ff);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                text-transform: uppercase;
            }

            .brand {
                font-size: 1.2rem;
                letter-spacing: 8px;
                color: #888;
                margin-top: 10px;
                display: block;
                font-weight: 300;
            }

            .status-dot {
                height: 10px;
                width: 10px;
                background-color: #00ff88;
                border-radius: 50%;
                display: inline-block;
                margin-right: 8px;
                box-shadow: 0 0 10px #00ff88;
            }

            @keyframes fadeIn {
                from { opacity: 0; transform: translateY(20px); }
                to { opacity: 1; transform: translateY(0); }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Home Page Baby</h1>
            <span class="brand"><span class="status-dot"></span>ELISERVER</span>
        </div>
    </body>
    </html>
    """