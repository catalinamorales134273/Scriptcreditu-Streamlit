release: bash railway_startup.sh
web: gunicorn Scriptcreditu.wsgi --log-file -
streamlit: streamlit run streamlit_app.py --server.port=$PORT --server.address=0.0.0.0
