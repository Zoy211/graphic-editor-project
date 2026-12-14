from PIL import Image
import numpy as np

def test_grayscale_canvas():
    img = Image.new("L", (100, 100), color=255)
    assert img.mode == "L", "Изображение должно быть строго в оттенках серого (mode='L')"
    assert img.size == (100, 100), "Неверный размер холста"
    arr = np.asarray(img)
    assert arr.ndim == 2, "Массив изображения должен быть двумерным (без каналов RGB)"
    print("Тест пройден успешно: соблюдён режим Grayscale!")

if __name__ == "__main__":
    test_grayscale_canvas()
