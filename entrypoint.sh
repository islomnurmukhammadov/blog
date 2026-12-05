#!/bin/bash

set -e

python3.15 manage.py migrate
python3.15 manage.py runserver 0.0.0.0:8000