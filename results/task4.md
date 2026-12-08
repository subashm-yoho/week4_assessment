# Task 4 results (model: gemini-3.5-flash-lite)

## 1. Classification accuracy (temperature 0)
v1: category 15/15 | category+priority 14/15 (93%)  
v2: category 15/15 | category+priority 13/15 (87%)  
v3: category 15/15 | category+priority 14/15 (93%)  

## 2. Chain-of-thought
Without CoT: 5/5  
With CoT: 5/5  

## 3. Temperature and top-p

**temperature=0**: 1/5 unique
- Steeped in tradition, poured with passion.
- Steeped in tradition, poured with passion.
- Steeped in tradition, poured with passion.
- Steeped in tradition, poured with passion.
- Steeped in tradition, poured with passion.

**temperature=0.7**: 2/5 unique
- Sip the calm, steep the soul.
- Steeped in tradition, poured with passion.
- Steeped in tradition, poured with passion.
- Steeped in tradition, poured with passion.
- Steeped in tradition, poured with passion.

**temperature=1.2**: 2/5 unique
- Steeped in tradition, poured with passion.
- Steeped in tradition, poured with passion.
- "Sip the serenity, steep the soul."
- Steeped in tradition, poured with passion.
- Steeped in tradition, poured with passion.

**top_p=0.3 (temperature=1)**: 3/5 unique
- Steeped in tradition, poured with passion.
- Sip the calm, steep the soul.
- Steeped in tradition, poured with passion.
- Steeped in tradition, poured with passion.
- "Every cup, a quiet moment."

**top_p=0.95 (temperature=1)**: 2/5 unique
- Steeped in tradition, poured with passion.
- Steeped in tradition, poured with passion.
- Steeped in tradition, poured with passion.
- "Sip the calm, one cup at a time."
- Steeped in tradition, poured with passion.

## 4. Structured output
Plain: 5/5 invalid JSON, 0 valid but different from expected  
JSON mode: 0/5 invalid JSON, 1 valid but different from expected  

## 5. Bad prompts rewritten

**Bad prompt:** Tell me about Python.

**Python** is one of the world’s most popular, powerful, and versatile programming languages. Created by Guido van Rossum and first released in 1991, Python was designed with a philosophy that emphasizes code readability and simplicity. 

Here is a comprehensive breakdown of what makes Python so special, why people use it, and what it’s used for.

---

### 1. Key Characteristics of Python
* **Easy to Read and Learn:** Python’s syntax closely resembles the English language. It uses clean formatting and relies on whitespace (indentation) rather than curly braces `{}` or semicolons `;` to structure code. This makes it beginner-friendly.
* **Interpreted Language:** Python code is executed line-by-line as it runs, which makes debugging easier.
* **Dynamically Typed:** You don't need to explicitly declare the data type of a variable (e.g., `x = 5` instead of `int x = 5`)—Python figures it out automatically.
* **High-Level:** It abstracts away complex computer memory management tasks, allowing developers to focus on solving problems rather than technical details.
* **Extensive Standard Library & Ecosystem:** Python comes with "batteries included," meaning it has built-in modules for handling tasks like reading JSON files, working with dates, and sending emails. Furthermore, its third-party repository (PyPI) hosts hundreds of thousands of free packages.

---

### 2. What is Python Used For?
Because Python is a general-purpose language, it is used across a massive range of industries:

* **Data Science & Machine Learning:** Python is the undisputed king of AI and data analysis. Libraries like **Pandas** (data manipulation), **NumPy** (numerical computing), **TensorFlow**, and **PyTorch** (machine learning and deep learning) make it the go-to tool for training AI models.
* **Web Development:** Python powers the back-end of many major websites and apps. Frameworks like **Django** and **Flask** allow developers to build secure, scalable web applications quickly (Instagram and Spotify use Python heavily).
* **Automation & Scripting:** If a task is boring and repetitive (like renaming 500 files, scraping data from a website, or filling out forms), Python can automate it in just a few lines of code.
* **Cybersecurity:** Ethical hackers and security professionals use Python for penetration testing, writing exploit scripts, and analyzing malware.
* **Software Prototyping:** Startups often use Python to build minimum viable products (MVPs) quickly before rewriting them in faster languages if needed.

---

### 3. A Quick Code Example
To show you how readable Python is, here is a simple script that prints "Hello, World!" and checks if a number is even or odd:

```python
# A simple Python function
def check_even_odd(number):
    if number % 2 == 0:
        return f"{number} is even."
    else:
        return f"{number} is odd."


# Using the function
print(check_even_odd(10))  # Output: 10 is even.
```

---

### 4. Pros and Cons of Python

**Pros:**
* **Beginner-friendly:** You can write your first working program within minutes.
* **Massive Community:** If you run into a bug, chances are thousands of other developers have solved it on Stack Overflow.
* **Cross-platform:** Python runs seamlessly on Windows, macOS, Linux, and even mobile devices.
* **Career Opportunities:** Python developers are in extremely high demand globally, particularly in data and AI sectors.

**Cons:**
* **Execution Speed:** Because Python is an interpreted, dynamically typed language, it is generally slower than compiled languages like C++ or Rust. (However, it is usually fast *enough* for most applications).
* **Mobile Development:** Python is not the native language for mobile app development (Swift is used for iOS, and Kotlin/Java for Android), though frameworks like BeeWare make it possible.
* **Design Restrictions:** Because it uses dynamic typing, certain types of errors only show up when the code is actually running, rather than when it's being written.

---

### Summary
Python is often summarized by the phrase **"Developer Happiness."** It removes much of the friction of traditional programming, allowing both beginners and experts to build anything from simple automation scripts to complex neural networks with remarkable speed.

**Improved prompt:** Explain 3 reasons Python is used in data analysis, one line each, for a beginner.

1. **Easy to Learn:** Python has a simple, readable syntax that looks a lot like plain English, making it beginner-friendly.
2. **Powerful Libraries:** It offers specialized tools like Pandas and NumPy that make handling, cleaning, and analyzing huge amounts of data fast and simple.
3. **Great Visualizations:** Libraries like Matplotlib and Seaborn allow you to easily turn complex numbers into clear, colorful charts and graphs.

**Bad prompt:** Fix my email: send report fast

Here are a few ways to rewrite "send report fast," depending on who you are sending it to and how polite you want to be:

**Option 1: Professional & Direct (Best for colleagues or managers)**
> "Hi [Name], could you please send over the report as soon as possible? Thanks!"

**Option 2: Urgent (Best for time-sensitive deadlines)**
> "Hi [Name], I need the report urgently for an upcoming meeting. Please send it over by [Time/Today]."

**Option 3: Polite & Friendly (Best for everyday use)**
> "Hi [Name], whenever you get a chance today, could you please send me the latest report? Thank you!"

**Option 4: Short (Closest to your original, but better)**
> "Hi [Name], please send the report ASAP. Thanks!"

**Improved prompt:** Rewrite 'send report fast' as a polite 2-sentence email to my manager.

Subject: Report Request

Hi [Manager's Name],

When you have a moment, could you please send over the latest report? Thank you in advance!

Best regards,

[Your Name]

**Bad prompt:** Make it better: our app is good

To make that statement better, we need to know **who** you are talking to and **what** makes your app good. 

Here are a few ways to upgrade it, depending on your goal:

**Short & Punchy (Best for social media or landing pages)**
* "Our app changes the game."
* "Experience the app everyone is talking about."
* "Built for users who demand the best."

**Benefit-Driven (Tells the user *why* it's good)**
* "Our app makes your daily routine effortless."
* "Simplify your life with our top-rated app."
* "Get more done, in less time."

**Professional & Trustworthy (Best for business/B2B)**
* "Our app delivers seamless performance and reliable results."
* "Designed with precision to elevate your workflow."

**Casual & Friendly**
* "You’re going to love using our app."
* "We built an app that actually makes things fun."

**If you want to give me a little more detail (What does your app do?), I can give you a custom slogan!**

**Improved prompt:** Improve this app store line 'our app is good'. It is an expense tracker for students. Max 15 words, give one option.

Take control of your student budget and track expenses easily with our smart app.

What improved: clear task, audience, context, length and output format.