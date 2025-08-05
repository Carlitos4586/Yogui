from automation.anydesk_controller import AnyDeskController

if __name__ == "__main__":
    controller = AnyDeskController.get_instance()
    controller.start_anydesk()
    controller.connect_to_remote("123456789")  # Reemplaza con ID real
