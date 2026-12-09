import nltk

def launch_nltk_downloader():

    # The Code Below Avoids SSL Errors When Downloading the NLTK Data
    import ssl
    try:
        _create_unverified_https_context = ssl._create_unverified_context
    except AttributeError:
        pass
    else:
        ssl._create_default_https_context = _create_unverified_https_context

    nltk.download()

launch_nltk_downloader()