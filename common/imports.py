import os, re, json, uuid
from datetime import datetime

import requests
import chromadb
from dotenv import load_dotenv
from jinja2 import Environment, FileSystemLoader
from sentence_transformers import SentenceTransformer

load_dotenv()  