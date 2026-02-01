from main import BooksCollector
import pytest

class TestBooksCollector:

    def test_add_new_book_add_two_books(self, collector):
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        assert len(collector.get_books_genre()) == 2

    @pytest.mark.parametrize('name', ['a', 'a'*40])
    def test_add_new_book_with_min_and_max_limit_length(self, collector, name):
        collector.add_new_book(name)
        assert len(collector.get_books_genre()) == 1

    @pytest.mark.parametrize('name', ['', 'a'*41])
    def test_add_new_book_invalid_length(self, collector, name):
        collector.add_new_book(name)
        assert len(collector.get_books_genre()) == 0

    def test_set_book_genre_existing_book(self, collector):
        collector.add_new_book('Шерлок Холмс')
        collector.set_book_genre('Шерлок Холмс', 'Детективы')
        actual_genre = collector.get_book_genre('Шерлок Холмс')
        expected_genre = 'Детективы'
        assert actual_genre == expected_genre

    def test_get_book_genre_nonexistent_book(self, collector):
        result = collector.get_book_genre('Неведомая')
        assert result == None

    def test_get_books_with_specific_genre_empty_list(self, collector):
        result = collector.get_books_with_specific_genre('Фантастика')
        assert result == []

    def test_get_books_with_specific_genre(self, collector):
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')
        collector.add_new_book('Джейн Эйр')
        collector.set_book_genre('Джейн Эйр', 'Роман')
        result = collector.get_books_with_specific_genre('Фантастика')
        assert result == ['Дюна']

    def test_get_books_for_children(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Фантастика')
        collector.add_new_book('Шерлок Холмс')
        collector.set_book_genre('Шерлок Холмс', 'Детективы')
        result = collector.get_books_for_children()
        assert result == ['Гарри Поттер']

    def test_add_book_in_favorites(self, collector):
        collector.add_new_book('Хоббит')
        collector.add_book_in_favorites('Хоббит')
        assert 'Хоббит' in collector.get_list_of_favorites_books() 

    def test_delete_book_from_favorites(self, collector):
        collector.add_new_book('Преступление и наказание')
        collector.add_book_in_favorites('Преступление и наказание')
        collector.delete_book_from_favorites('Преступление и наказание')
        assert 'Преступление и наказание' not in collector.get_list_of_favorites_books()