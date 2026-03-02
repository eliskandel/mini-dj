from pages import home
from src.auth.urls import urlpaths as auth_urls

urlpaths = {
    '/': home,
}

def list_app_urls(prefix, app_urls):
    html = f"<h1>Available routes under /{prefix}</h1><ul>"
    for path in app_urls.keys():
        
        full_path = f"/{prefix.strip('/')}/{path.lstrip('/')}"
        html += f'<li><a href="{full_path}">{full_path}</a></li>'
    html += "</ul>"
    html += "<p>Click a link to visit the page!</p>"
    return html

def include(prefix, app_urls):
    prefix = prefix.rstrip("/")  
    for path, handler in app_urls.items():
        path = path.lstrip("/")    
        full_path = f"/{prefix}/{path}"
        urlpaths[full_path] = handler

    index_path = f"/{prefix}/"
    urlpaths[index_path] = lambda: list_app_urls(prefix, app_urls)

include("auth", auth_urls)