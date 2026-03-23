import flet as ft

def main(page: ft.Page):
    page.title = "Rainbow Color Mixer"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    
    #color values
    red_value = 128
    green_value = 128
    blue_value = 128
    
    def update_color(e):
        r = int(red_slider.value)
        g = int(green_slider.value)
        b = int(blue_slider.value)
        
        page.bgcolor = f"#{r:02x}{g:02x}{b:02x}"
        
        rgb_text.value = f"RGB: ({r}, {g}, {b})"
        page.update()
    

    red_slider = ft.Slider(
        min=0, max=255, value=128,
        label="Red: {value}",
        on_change=update_color
    )
    
    green_slider = ft.Slider(
        min=0, max=255, value=128,
        label="Green: {value}",
        on_change=update_color
    )
    
    blue_slider = ft.Slider(
        min=0, max=255, value=128,
        label="Blue: {value}",
        on_change=update_color
    )

    rgb_text = ft.Text("RGB: (128, 128, 128)", size=20, color="white")
    
    page.add(
        ft.Text("Rainbow Color Mixer", size=30, weight="bold", color="white"),
        ft.Text("Red", weight="bold", color="red"),
        red_slider,
        ft.Text("Green", weight="bold", color="green"),
        green_slider,
        ft.Text("Blue", weight="bold", color="blue"),
        blue_slider,
        rgb_text
    )
    
    update_color(None)

ft.run(main=main)