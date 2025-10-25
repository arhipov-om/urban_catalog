
from uuid import UUID
import pytest

from urban_catalog.domain.entities.activity import Activity


# Фикстура для создания тестового дерева
@pytest.fixture
def sample_tree():
    # Корень: Каталог
    catalog = Activity.create(name="Каталог")

    # Уровень 1: Еда, Автомобили
    food = Activity.create(name="Еда", parent_uid=catalog.uid)
    cars = Activity.create(name="Автомобили", parent_uid=catalog.uid)
    catalog.add_child(food)
    catalog.add_child(cars)

    # Уровень 2: Подкатегории Еда
    meat = Activity.create(name="Мясная продукция", parent_uid=food.uid)
    dairy = Activity.create(name="Молочная продукция", parent_uid=food.uid)
    food.add_child(meat)
    food.add_child(dairy)

    # Уровень 2: Подкатегории Автомобили
    trucks = Activity.create(name="Грузовые", parent_uid=cars.uid)
    passenger = Activity.create(name="Легковые", parent_uid=cars.uid)
    cars.add_child(trucks)
    cars.add_child(passenger)

    # Уровень 3: Подкатегории Легковые
    parts = Activity.create(name="Запчасти", parent_uid=passenger.uid)
    accessories = Activity.create(name="Аксессуары", parent_uid=passenger.uid)
    passenger.add_child(parts)
    passenger.add_child(accessories)

    return catalog


def test_activity_creation():
    """Проверяем создание активности с корректными атрибутами."""
    activity = Activity.create(name="Тест")
    assert isinstance(activity.uid, UUID)
    assert activity.name == "Тест"
    assert activity.parent_uid is None
    assert activity.parent is None
    assert activity.children == []
    assert activity.get_depth() == 1


def test_add_child():
    """Проверяем добавление дочерней активности."""
    parent = Activity.create(name="Родитель")
    child = Activity.create(name="Ребёнок", parent_uid=parent.uid)
    parent.add_child(child)

    assert len(parent.children) == 1
    assert parent.children[0] == child
    assert child.parent == parent
    assert child.parent_uid == parent.uid
    assert child.get_depth() == 2


def test_max_depth_limit():
    """Проверяем ограничение максимальной глубины (3 уровня)."""
    root = Activity.create(name="Корень")
    level1 = Activity.create(name="Уровень 1", parent_uid=root.uid)
    level2 = Activity.create(name="Уровень 2", parent_uid=level1.uid)
    level3 = Activity.create(name="Уровень 3", parent_uid=level2.uid)

    root.add_child(level1)
    level1.add_child(level2)
    level2.add_child(level3)

    # Проверяем, что глубина корректна
    assert root.get_depth() == 1
    assert level1.get_depth() == 2
    assert level2.get_depth() == 3
    assert level3.get_depth() == 4

    # Проверяем, что добавление на уровень 4 вызывает ошибку
    level4 = Activity.create(name="Уровень 4", parent_uid=level3.uid)
    with pytest.raises(ValueError, match="Нельзя добавить более 3 уровней вложенности"):
        level3.add_child(level4)


def test_get_all_descendant_ids(sample_tree):
    """Проверяем получение всех UUID потомков."""
    food = next(child for child in sample_tree.children if child.name == "Еда")
    descendant_ids = food.get_all_descendant_ids()

    # Ожидаем UUID для Еды, Мясная продукция, Молочная продукция
    assert len(descendant_ids) == 3
    assert food.uid in descendant_ids
    assert any(child.uid in descendant_ids for child in food.children if child.name == "Мясная продукция")
    assert any(child.uid in descendant_ids for child in food.children if child.name == "Молочная продукция")

    # Проверяем для Легковых
    passenger = next(child for child in sample_tree.children[1].children if child.name == "Легковые")
    descendant_ids = passenger.get_all_descendant_ids()
    assert len(descendant_ids) == 3
    assert passenger.uid in descendant_ids
    assert any(child.uid in descendant_ids for child in passenger.children if child.name == "Запчасти")
    assert any(child.uid in descendant_ids for child in passenger.children if child.name == "Аксессуары")


def test_get_depth(sample_tree):
    """Проверяем вычисление глубины для узлов на разных уровнях."""
    # Корень: Каталог
    assert sample_tree.get_depth() == 1

    # Уровень 1: Еда
    food = next(child for child in sample_tree.children if child.name == "Еда")
    assert food.get_depth() == 2

    # Уровень 2: Мясная продукция
    meat = next(child for child in food.children if child.name == "Мясная продукция")
    assert meat.get_depth() == 3

    # Уровень 3: Запчасти
    passenger = next(child for child in sample_tree.children[1].children if child.name == "Легковые")
    parts = next(child for child in passenger.children if child.name == "Запчасти")
    assert parts.get_depth() == 4


def test_parent_child_relationship(sample_tree):
    """Проверяем корректность связей родитель-дети."""
    food = next(child for child in sample_tree.children if child.name == "Еда")
    meat = next(child for child in food.children if child.name == "Мясная продукция")

    assert meat.parent == food
    assert meat.parent_uid == food.uid
    assert food in sample_tree.children
    assert meat in food.children


def test_create_with_parent_uid():
    """Проверяем создание активности с указанным parent_uid."""
    parent = Activity.create(name="Родитель")
    child = Activity.create(name="Ребёнок", parent_uid=parent.uid)

    assert child.parent_uid == parent.uid
    assert child.parent is None  # parent не установлен, пока не вызван add_child
    parent.add_child(child)
    assert child.parent == parent