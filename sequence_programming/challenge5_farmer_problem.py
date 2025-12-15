def farmer_sales():
    total_land = 80
    segment_land = total_land / 5  # 16 acres each

    # Tomato sales
    tomato_30 = 0.30 * segment_land * 10 * 1000 * 7
    tomato_70 = 0.70 * segment_land * 12 * 1000 * 7
    tomato_sales = tomato_30 + tomato_70

    # Potato sales
    potato_sales = segment_land * 10 * 1000 * 20

    # Cabbage sales
    cabbage_sales = segment_land * 14 * 1000 * 24

    # Sunflower sales
    sunflower_sales = segment_land * 0.7 * 1000 * 200

    # Sugarcane sales
    sugarcane_sales = segment_land * 45 * 4000

    # Overall sales
    total_sales = (tomato_sales + potato_sales +
                   cabbage_sales + sunflower_sales + sugarcane_sales)

    # Chemical-free sales (after 11 months)
    chemical_free_sales = (tomato_sales + potato_sales +
                           cabbage_sales + sunflower_sales)

    return total_sales, chemical_free_sales
