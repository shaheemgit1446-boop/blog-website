from flask import Flask, request, redirect, session

app = Flask(__name__)
app.secret_key = "secret"

users = []
posts = []


# Main Layout
def layout(content):

    return f"""

    <html>

    <head>

        <title>Professional Blog</title>

        <style>

            *{{
                margin:0;
                padding:0;
                box-sizing:border-box;
                font-family:Arial;
            }}

            body{{
                background:#0f172a;
                color:white;
            }}

            .navbar{{
                background:#1e293b;
                padding:20px;
                display:flex;
                justify-content:space-between;
                align-items:center;
                box-shadow:0 2px 10px rgba(0,0,0,0.5);
            }}

            .logo{{
                font-size:28px;
                font-weight:bold;
                color:#38bdf8;
            }}

            .nav-links a{{
                color:white;
                text-decoration:none;
                margin-left:20px;
                font-size:16px;
                transition:0.3s;
            }}

            .nav-links a:hover{{
                color:#38bdf8;
            }}

            .container{{
                width:85%;
                margin:auto;
                margin-top:40px;
            }}

            .hero{{
                text-align:center;
                margin-bottom:50px;
            }}

            .hero h1{{
                font-size:50px;
                margin-bottom:10px;
                color:#38bdf8;
            }}

            .hero p{{
                color:#cbd5e1;
                font-size:18px;
            }}

            .card{{
                background:#1e293b;
                padding:25px;
                border-radius:15px;
                margin-bottom:30px;
                box-shadow:0 0 15px rgba(0,0,0,0.3);
                transition:0.3s;
            }}

            .card:hover{{
                transform:translateY(-5px);
            }}

            .card h2{{
                color:#38bdf8;
                margin-bottom:15px;
            }}

            .card p{{
                line-height:1.6;
                margin-bottom:20px;
            }}

            .author{{
                color:#94a3b8;
                font-size:14px;
            }}

            .btn{{
                padding:10px 18px;
                border:none;
                border-radius:8px;
                text-decoration:none;
                color:white;
                font-size:14px;
                cursor:pointer;
                margin-right:10px;
            }}

            .edit-btn{{
                background:#0ea5e9;
            }}

            .delete-btn{{
                background:#ef4444;
            }}

            .form-box{{
                width:500px;
                margin:auto;
                background:#1e293b;
                padding:30px;
                border-radius:15px;
                box-shadow:0 0 15px rgba(0,0,0,0.4);
            }}

            .form-box h1{{
                margin-bottom:20px;
                color:#38bdf8;
                text-align:center;
            }}

            input, textarea{{
                width:100%;
                padding:14px;
                margin-bottom:20px;
                border:none;
                border-radius:10px;
                background:#334155;
                color:white;
                font-size:15px;
            }}

            textarea{{
                resize:none;
            }}

            button{{
                width:100%;
                padding:14px;
                background:#38bdf8;
                border:none;
                border-radius:10px;
                color:white;
                font-size:16px;
                cursor:pointer;
                transition:0.3s;
            }}

            button:hover{{
                background:#0ea5e9;
            }}

        </style>

    </head>

    <body>

        <div class="navbar">

            <div class="logo">MyBlog</div>

            <div class="nav-links">

                <a href="/">Home</a>
                <a href="/register">Register</a>
                <a href="/login">Login</a>
                <a href="/create">Create Post</a>
                <a href="/logout">Logout</a>

            </div>

        </div>

        <div class="container">

            {content}

        </div>

    </body>

    </html>

    """


# Home Page
@app.route('/')
def home():

    content = """

    <div class="hero">

        <h1>Professional Blog Website</h1>

        <p>Create and share your ideas beautifully.</p>

    </div>

    """

    for i, post in enumerate(posts):

        content += f"""

        <div class="card">

            <h2>{post['title']}</h2>

            <p>{post['content']}</p>

            <div class="author">
                Written by {post['user']}
            </div>

            <br>

            <a class="btn edit-btn" href="/edit/{i}">Edit</a>

            <a class="btn delete-btn" href="/delete/{i}">Delete</a>

        </div>

        """

    return layout(content)


# Register
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        users.append({
            'username': username,
            'password': password
        })

        return redirect('/login')

    content = """

    <div class="form-box">

        <h1>Create Account</h1>

        <form method="POST">

            <input type="text" name="username" placeholder="Enter Username">

            <input type="password" name="password" placeholder="Enter Password">

            <button type="submit">Register</button>

        </form>

    </div>

    """

    return layout(content)


# Login
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        for user in users:

            if user['username'] == username and user['password'] == password:

                session['user'] = username

                return redirect('/')

    content = """

    <div class="form-box">

        <h1>Login</h1>

        <form method="POST">

            <input type="text" name="username" placeholder="Enter Username">

            <input type="password" name="password" placeholder="Enter Password">

            <button type="submit">Login</button>

        </form>

    </div>

    """

    return layout(content)


# Logout
@app.route('/logout')
def logout():

    session.pop('user', None)

    return redirect('/')


# Create Post
@app.route('/create', methods=['GET', 'POST'])
def create():

    if 'user' not in session:

        return redirect('/login')

    if request.method == 'POST':

        title = request.form['title']
        content = request.form['content']

        posts.append({
            'title': title,
            'content': content,
            'user': session['user']
        })

        return redirect('/')

    content = """

    <div class="form-box">

        <h1>Create Blog Post</h1>

        <form method="POST">

            <input type="text" name="title" placeholder="Post Title">

            <textarea name="content" rows="8" placeholder="Write your blog content"></textarea>

            <button type="submit">Publish Post</button>

        </form>

    </div>

    """

    return layout(content)


# Edit Post
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):

    if request.method == 'POST':

        posts[id]['title'] = request.form['title']
        posts[id]['content'] = request.form['content']

        return redirect('/')

    post = posts[id]

    content = f"""

    <div class="form-box">

        <h1>Edit Post</h1>

        <form method="POST">

            <input type="text" name="title" value="{post['title']}">

            <textarea name="content" rows="8">{post['content']}</textarea>

            <button type="submit">Update Post</button>

        </form>

    </div>

    """

    return layout(content)


# Delete Post
@app.route('/delete/<int:id>')
def delete(id):

    posts.pop(id)

    return redirect('/')


# Run App
if __name__ == '__main__':
    app.run(debug=True)