import numpy as np
import urllib.request



def get_info(html, a, b):
    st = html.find(a)
    i = st + len(a) + 1
    while (i<len(html)) and (html[i:i+len(b)] != b):
        i += 1
    res = html[st + len(a):i]
    return res



def get_all_authors(html, a, b):
    F, L = [], []
    while a in html:
        st = html.find(a)
        i = st + len(a) + 1
        while ((i<len(html)) and (html[i:i+len(b)] != b)) or i<=10:
            i += 1
        res = html[st + len(a):i]
        html = html.replace(a, '', 1)
        res = res.replace('"', '')
        name = res.split(',')
        L.append(name[0])
        F.append(name[1][1:])
    return F, L



def get_pages(html):
    FP = get_info(html, '<meta name="prism.startingPage" content=', '/>').replace('"', '')
    if '<meta name="prism.endingPage" content=' in html:
        LP = get_info(html, '<meta name="prism.endingPage" content=', '/>').replace('"', '')
    else:
        LP = '-1'
    FP = FP.replace(' ', '')
    LP = LP.replace(' ', '')
    return FP, LP



def get_volume(html, vol):
    V = get_info(html, vol, '>').replace('"', '')
    return V



def get_DOI(html, dd, da):
    if (dd not in html) and (da not in html):
        doi, arXiv = '', ''
    
    if (dd in html) and (da not in html):
        ddd = get_info(html, dd, '>').replace('"', '')
        if '/arXiv.' in ddd:
            n = ddd.find('/arXiv.')
            doi = ddd[0:n-1]
            arXiv = ddd[n+7:-1]
        else:
            doi = ddd
            arXiv = ''
    
    if (dd in html) and (da in html):
        doi = get_info(html, dd, '>').replace('"', '')
        arXiv = get_info(html, da, ' /').replace('"', '')
    
    return doi, arXiv



def make_link(title, FN, LN, FP, LP, year, journal, V, lang, link, Bibcode, doi, arXiv):
    wiki = '<ref name=":'+Bibcode+'">{{Cite book'
    wiki += '|title='+title
    wiki += '|url='+link
    wiki += '|last='+LN[0]
    wiki += '|first='+FN[0]
    if len(LN)>1:
        for i in range(1, len(LN)):
            wiki += '|last'+str(i+1)+'='+LN[i]
            wiki += '|first'+str(i+1)+'='+FN[i]
    wiki += '|year='+year
    wiki += '|publisher='+journal
    wiki += '|volume='+V
    if LP == '-1':
        wiki += '|pages='+FP
    if LP != '-1':
        wiki += '|pages='+FP+'-'+LP
    wiki += '|language='+lang
    wiki += '|bibcode='+Bibcode
    if doi != '':
        wiki += '|doi='+doi
    if arXiv != '':
        wiki += '|arxiv='+arXiv
    wiki += '}}</ref>'
    return wiki



def Refence_generator(Bibcode):
    start = 'https://ui.adsabs.harvard.edu/abs/'
    finish = '/abstract'

    f = urllib.request.urlopen(start+Bibcode+finish)
    html = f.read().decode("utf8")
    f.close()

    title = get_info(html, '<title>', '</title>').replace(' - NASA/ADS', '')
    FN, LN = get_all_authors(html, '<meta property="article:author" content=', '>')
    FP, LP = get_pages(html)
    journal = get_info(html, '<meta name="citation_journal_title" content=', '>').replace('"', '')
    V = get_volume(html, '<meta name="citation_volume" content=')
    lang = get_info(html, '<meta name="citation_language" content=', '>').replace('"', '')
    year = get_info(html, '<meta name="citation_date" content=', '>').replace('"', '')
    link = 'https://articles.adsabs.harvard.edu/abs/' + Bibcode + '/abstract'
    doi, arXiv = get_DOI(html, '<meta name="citation_doi" content=', '<meta name="citation_arxiv_id" content="arXiv:')

    wiki = make_link(title, FN, LN, FP, LP, year, journal, V, lang, link, Bibcode, doi, arXiv)
    return wiki



wiki = Refence_generator('2014EPSC....9..560H')
print(wiki)
