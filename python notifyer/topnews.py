import requests
import xml.etree.ElementTree as ET

# url of news rss feed
RSS_FEED_URL = "http://feeds.bbci.co.uk/news/rss.xml"

def loadRSS():
    '''
    utility function to load RSS feed
    '''
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    # create HTTP request response object
    resp = requests.get(RSS_FEED_URL, headers=headers)

    # return response content
    return resp.content

def parseXML(rss):
    '''
    utility function to parse XML format rss feed
    '''
    # create element tree root object
    root = ET.fromstring(rss)

    # create empty list for news items
    newsitems = []

    # iterate news items
    for item in root.findall('./channel/item'):
        news = {}

        # iterate child elements of item
        for child in item:
            # handle possible namespaces or specific tags
            tag = child.tag
            if '}' in tag:
                tag = tag.split('}', 1)[1]
            
            if tag == 'content' or tag == 'media':
                 news['media'] = child.attrib.get('url')
            else:
                # Store the text, handling bytes if necessary
                val = child.text
                if val:
                    news[tag] = val
        
        newsitems.append(news)

    # return news items list
    return newsitems

def topStories():
    '''
    main function to generate and return news items
    '''
    # load rss feed
    rss = loadRSS()

    # parse XML
    newsitems = parseXML(rss)
    return newsitems
