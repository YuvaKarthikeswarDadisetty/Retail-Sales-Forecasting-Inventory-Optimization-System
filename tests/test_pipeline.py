import os

def test_files_exist():
    assert os.path.exists("data/raw/retail_sales.csv")
    assert os.path.exists("outputs/forecast.csv")
    assert os.path.exists("outputs/inventory_recommendations.csv")

def test_images_exist():
    assert os.path.exists("images/sales_trend.png")
    assert os.path.exists("images/actual_vs_forecast.png")

if __name__ == "__main__":
    test_files_exist()
    test_images_exist()
    print("✅ All tests passed!")