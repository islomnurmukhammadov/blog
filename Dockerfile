FROM python:3.15.2
WORKDIR /blog
COPY . /blog/

RUN pip install pipenv

COPY Pipfile Pipfile.lock ./

RUN pipenv install --system --deploy

COPY . .

EXPOSE 8000
ENTRYPOINT ["/blog/entrypoint.sh"]