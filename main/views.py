from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Author, Book, Article
from django.http import HttpResponse


def home(request):
    return HttpResponse('home page')


@api_view(['GET', 'POST'])
def list_author(request):
    if request.method == 'GET':
        authors = Author.objects.all()
        data = [
            {
                'id': author.id,
                'name': author.name,
                'email': author.email
            }
            for author in authors
        ]
        return Response(data=data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        name = request.data.get('name')
        email = request.data.get('email')

        if not name or not email:
            return Response({'error': 'name and email required'}, status=status.HTTP_400_BAD_REQUEST)

        author = Author.objects.create(name=name, email=email)
        return Response({'success': f'Author {author.name} created'}, status=status.HTTP_201_CREATED)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def detail_author(request, id):
    try:
        author = Author.objects.get(id=id)
    except Author.DoesNotExist:
        return Response({'error': 'author not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        data = {
            'id': author.id,
            'name': author.name,
            'email': author.email
        }
        return Response(data=data, status=status.HTTP_200_OK)

    elif request.method == 'PUT':
        author.name = request.data.get('name')
        author.email = request.data.get('email')
        author.save()
        return Response({'success': f'Author {id} fully updated'}, status=status.HTTP_200_OK)

    elif request.method == 'PATCH':
        if 'name' in request.data:
            author.name = request.data.get('name')
        if 'email' in request.data:
            author.email = request.data.get('email')
        author.save()
        return Response({'success': f'Author {id} partially updated'}, status=status.HTTP_200_OK)

    elif request.method == 'DELETE':
        author.delete()
        return Response({'success': f'Author {id} deleted'}, status=status.HTTP_200_OK)




@api_view(['GET', 'POST'])
def list_book(request):
    if request.method == 'GET':
        books = Book.objects.all()
        data = [
            {
                'id': book.id,
                'title': book.title,
                'author': book.author.name if book.author else None,
                'published_date': book.published_date
            }
            for book in books
        ]
        return Response(data=data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        title = request.data.get('title')
        author_id = request.data.get('author')
        published_date = request.data.get('published_date')

        if not (title and author_id and published_date):
            return Response({'error': 'title, author and published_date required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            author = Author.objects.get(id=author_id)
        except Author.DoesNotExist:
            return Response({'error': 'author not found'}, status=status.HTTP_404_NOT_FOUND)

        book = Book.objects.create(
            title=title,
            author=author,
            published_date=published_date
        )
        return Response({'success': f'Book "{book.title}" added'}, status=status.HTTP_201_CREATED)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def detail_book(request, id):
    try:
        book = Book.objects.get(id=id)
    except Book.DoesNotExist:
        return Response({'error': 'book not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        data = {
            'id': book.id,
            'title': book.title,
            'author': book.author.name if book.author else None,
            'published_date': book.published_date
        }
        return Response(data=data, status=status.HTTP_200_OK)

    elif request.method == 'PUT':
        title = request.data.get('title')
        author_id = request.data.get('author')
        published_date = request.data.get('published_date')

        if not (title and author_id and published_date):
            return Response({'error': 'All fields required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            author = Author.objects.get(id=author_id)
        except Author.DoesNotExist:
            return Response({'error': 'author not found'}, status=status.HTTP_404_NOT_FOUND)

        book.title = title
        book.author = author
        book.published_date = published_date
        book.save()

        return Response({'success': f'Book {id} fully updated'}, status=status.HTTP_200_OK)

    elif request.method == 'PATCH':
        if 'title' in request.data:
            book.title = request.data.get('title')
        if 'author' in request.data:
            try:
                author = Author.objects.get(id=request.data.get('author'))
                book.author = author
            except Author.DoesNotExist:
                return Response({'error': 'author not found'}, status=status.HTTP_404_NOT_FOUND)
        if 'published_date' in request.data:
            book.published_date = request.data.get('published_date')

        book.save()
        return Response({'success': f'Book {id} partially updated'}, status=status.HTTP_200_OK)

    elif request.method == 'DELETE':
        book.delete()
        return Response({'success': f'Book {id} deleted'}, status=status.HTTP_200_OK)



@api_view(['GET', 'POST'])
def list_article(request):
    if request.method == 'GET':
        articles = Article.objects.all()
        data = [
            {
                'id': article.id,
                'title': article.title,
                'content': article.content,
                'author': article.author.name if article.author else None
            }
            for article in articles
        ]
        return Response(data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        title = request.data.get('title')
        content = request.data.get('content')
        author_id = request.data.get('author')

        if not (title and content and author_id):
            return Response({'error': 'title, content va author kiritish shart!'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            author = Author.objects.get(id=author_id)
        except Author.DoesNotExist:
            return Response({'error': 'Bunday author topilmadi'}, status=status.HTTP_404_NOT_FOUND)

        article = Article.objects.create(title=title, content=content, author=author)
        return Response({'success': f'Article "{article.title}" yaratildi'}, status=status.HTTP_201_CREATED)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def detail_article(request, id):
    try:
        article = Article.objects.get(id=id)
    except Article.DoesNotExist:
        return Response({'error': 'Article topilmadi'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        data = {
            'id': article.id,
            'title': article.title,
            'content': article.content,
            'author': article.author.name if article.author else None
        }
        return Response(data, status=status.HTTP_200_OK)

    elif request.method == 'PUT':
        title = request.data.get('title')
        content = request.data.get('content')
        author_id = request.data.get('author')

        if not (title and content and author_id):
            return Response({'error': 'Barcha maydonlarni toldiring!'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            author = Author.objects.get(id=author_id)
        except Author.DoesNotExist:
            return Response({'error': 'Bunday author topilmadi'}, status=status.HTTP_404_NOT_FOUND)

        article.title = title
        article.content = content
        article.author = author
        article.save()

        return Response({'success': f'Article {id} yangilandi'}, status=status.HTTP_200_OK)

    elif request.method == 'PATCH':
        if 'title' in request.data:
            article.title = request.data.get('title')
        if 'content' in request.data:
            article.content = request.data.get('content')
        if 'author' in request.data:
            try:
                author = Author.objects.get(id=request.data.get('author'))
                article.author = author
            except Author.DoesNotExist:
                return Response({'error': 'Bunday author topilmadi'}, status=status.HTTP_404_NOT_FOUND)

        article.save()
        return Response({'success': f'Article {id} qisman yangilandi'}, status=status.HTTP_200_OK)

    elif request.method == 'DELETE':
        article.delete()
        return Response({'success': f'Article {id} ochirildi'}, status=status.HTTP_200_OK)
