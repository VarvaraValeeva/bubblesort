import pytest
from sort import bubble_sort


class TestBubbleSort:
    """Тесты для функции bubble_sort"""

    def test_basic_sort(self):
        """Тест базовой сортировки"""
        nums = [5, 2, 1, 8, 4]
        bubble_sort(nums)
        assert nums == [1, 2, 4, 5, 8]

    def test_empty_list(self):
        """Тест пустого списка"""
        nums = []
        bubble_sort(nums)
        assert nums == []

    def test_single_element(self):
        """Тест списка с одним элементом"""
        nums = [42]
        bubble_sort(nums)
        assert nums == [42]

    def test_already_sorted(self):
        """Тест уже отсортированного списка"""
        nums = [1, 2, 3, 4, 5]
        bubble_sort(nums)
        assert nums == [1, 2, 3, 4, 5]

    def test_reverse_sorted(self):
        """Тест обратно отсортированного списка"""
        nums = [5, 4, 3, 2, 1]
        bubble_sort(nums)
        assert nums == [1, 2, 3, 4, 5]

    def test_with_duplicates(self):
        """Тест списка с дубликатами"""
        nums = [3, 1, 4, 1, 5, 9, 2, 6, 5]
        bubble_sort(nums)
        assert nums == [1, 1, 2, 3, 4, 5, 5, 6, 9]

    def test_negative_numbers(self):
        """Тест списка с отрицательными числами"""
        nums = [-3, 5, -1, 0, 2, -7]
        bubble_sort(nums)
        assert nums == [-7, -3, -1, 0, 2, 5]

    def test_all_same_elements(self):
        """Тест списка с одинаковыми элементами"""
        nums = [7, 7, 7, 7]
        bubble_sort(nums)
        assert nums == [7, 7, 7, 7]

    def test_two_elements(self):
        """Тест списка из двух элементов"""
        nums = [2, 1]
        bubble_sort(nums)
        assert nums == [1, 2]
