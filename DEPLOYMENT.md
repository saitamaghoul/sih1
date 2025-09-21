# 🚀 Streamlit Cloud Deployment Guide

This guide will help you deploy your AI-Powered Timetable Generator to Streamlit Cloud.

## 📋 Prerequisites

1. **GitHub Account**: You need a GitHub account
2. **GitHub Repository**: Your code should be in a GitHub repository
3. **Streamlit Account**: Sign up at [share.streamlit.io](https://share.streamlit.io)

## 🔧 Deployment Steps

### Step 1: Prepare Your Repository

1. **Push your code to GitHub**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: AI-Powered Timetable Generator"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git push -u origin main
   ```

### Step 2: Deploy on Streamlit Cloud

1. **Go to [share.streamlit.io](https://share.streamlit.io)**
2. **Click "New app"**
3. **Fill in the details**:
   - **Repository**: `YOUR_USERNAME/YOUR_REPO_NAME`
   - **Branch**: `main`
   - **Main file path**: `streamlit_app.py`
   - **App URL**: Choose a custom URL (optional)

4. **Click "Deploy!"**

### Step 3: Configure Environment (Optional)

If you need environment variables:
1. Go to your app's settings
2. Add environment variables in the "Secrets" section

## 📁 Required Files for Deployment

Your repository should contain these files:

```
sih/
├── streamlit_app.py          # Main app file (entry point)
├── requirements.txt          # Python dependencies
├── .streamlit/
│   └── config.toml          # Streamlit configuration
├── packages.txt             # System packages (optional)
├── backend_service.py       # Backend service (optional)
└── README.md               # Documentation
```

## 🔧 Configuration Files

### `streamlit_app.py`
- This is the main entry point for Streamlit Cloud
- Contains the complete application logic
- Handles both basic and backend modes

### `requirements.txt`
```
streamlit>=1.25.0
pandas>=1.5.0
plotly>=5.0.0
```

### `.streamlit/config.toml`
```toml
[theme]
primaryColor = "#667eea"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f8f9fa"
textColor = "#262730"
font = "sans serif"

[server]
headless = true
port = 8501
enableCORS = false
enableXsrfProtection = false

[browser]
gatherUsageStats = false
```

## 🚨 Important Notes

1. **File Size Limits**: Streamlit Cloud has file size limits
2. **Memory Limits**: Free tier has memory constraints
3. **Database**: SQLite databases are ephemeral (data is lost on restart)
4. **Secrets**: Use Streamlit's secrets management for sensitive data

## 🔄 Updating Your App

1. **Make changes to your code**
2. **Commit and push to GitHub**:
   ```bash
   git add .
   git commit -m "Update app"
   git push
   ```
3. **Streamlit Cloud will automatically redeploy**

## 🐛 Troubleshooting

### Common Issues:

1. **Import Errors**: Make sure all dependencies are in `requirements.txt`
2. **File Not Found**: Check file paths are correct
3. **Memory Issues**: Optimize your code for memory usage
4. **Slow Loading**: Consider reducing data size or optimizing algorithms

### Debug Mode:

Add this to your app for debugging:
```python
import streamlit as st
st.write("Debug info:", st.session_state)
```

## 📊 Performance Tips

1. **Use `@st.cache`** for expensive computations
2. **Optimize data loading** with smaller datasets
3. **Use `st.empty()`** for dynamic content
4. **Minimize imports** to reduce startup time

## 🔒 Security Considerations

1. **Don't hardcode secrets** in your code
2. **Use environment variables** for sensitive data
3. **Validate user inputs** to prevent injection attacks
4. **Limit file uploads** to prevent abuse

## 📈 Monitoring

1. **Check app logs** in Streamlit Cloud dashboard
2. **Monitor usage** and performance metrics
3. **Set up alerts** for errors or downtime

## 🎉 Success!

Once deployed, your app will be available at:
`https://YOUR_APP_NAME.streamlit.app`

Share this URL with users to access your AI-Powered Timetable Generator!

---

**Need help?** Check the [Streamlit Cloud documentation](https://docs.streamlit.io/streamlit-community-cloud) or [Streamlit forums](https://discuss.streamlit.io/).
