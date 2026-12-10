Anish CodeLab
A responsive Streamlit portfolio. All three images are original, byte-for-byte copies of the supplied files.
Run locally
```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Deploy
Extract the ZIP and upload its contents (including images and .streamlit) to a GitHub repository.
Open https://share.streamlit.io/ and create an app from the repository.
Choose your branch and set the main file path to `app.py`.
Deploy.
Optional contact link
In Streamlit Cloud advanced settings / Secrets, add `CONTACT_URL = "https://your-verified-business-contact-link"` using your real HTTPS business contact link. Until configured, the contact section displays a coming-soon message. For local use, put the same setting in `.streamlit/secrets.toml`. Do not commit that file.
Project descriptions are portfolio summaries, not live demos. The original logo retains its original tagline; the website uses Learn • Build • Innovate.
