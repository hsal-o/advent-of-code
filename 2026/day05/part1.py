from utils.input import get_lines
from enum import Enum

class ActionType(Enum):
    APPEND = 1,         # [A]
    MULTIPY = 2,        # [*A]
    DIVIDE = 3,         # [/A]
    REPLACE = 4,        # [A->B]
    OCTAL = 5,          # [oct]
    BACKSPACE = 6      # [bksp]

class Button:
    def __init__(self, action_type, value=None):
        self.action_type = action_type
        self.value = value

    def do_action(self, input):
        match self.action_type:
            case ActionType.APPEND:
                return do_append(input, self.value)
            case ActionType.MULTIPY:
                return do_multiply(input, self.value)
            case ActionType.DIVIDE:
                return do_divide(input, self.value)
            case ActionType.REPLACE:
                return do_replace(input, self.value[0], self.value[1])
            case ActionType.OCTAL:
                return do_octal(input)
            case ActionType.BACKSPACE:
                return do_backspace(input)

    def __str__(self):
        match self.action_type:
            case ActionType.APPEND:
                return f"[{self.value}]"
            case ActionType.MULTIPY:
                return f"[*{self.value}]"
            case ActionType.DIVIDE:
                return f"[/{self.value}]"
            case ActionType.REPLACE:
                return f"[{self.value[0]}->{self.value[1]}]"
            case ActionType.OCTAL:
                return f"[oct]"
            case ActionType.BACKSPACE:
                return f"[bksp]"

def do_append(input, value):
    return int(
        str(input) + str(value)
    )

def do_multiply(input, value):
    return input * value

def do_divide(input, value):
    return input // value

def do_replace(input, old_value, new_value):
    return int(
        str(input).replace(str(old_value), str(new_value))
    )

def do_octal(input):
    result = ""

    quotient = input
    while(True):
        new_quotient = quotient // 8
        result = str(quotient % 8) + result
        quotient = new_quotient

        if(quotient == 0): break

    return int(result)

def do_backspace(input):
    if(len(str(input)) == 1): return 0

    return int(
        str(input)[0:len(str(input))-1]
    )

def get_button(raw_button):
    content = raw_button.strip("[]")

    if(content == "oct"):
        return Button(ActionType.OCTAL)
    elif(content == "bksp"):
        return Button(ActionType.BACKSPACE)
    elif("->" in content):
        return Button(ActionType.REPLACE, [int(num) for num in content.split("->")])
    elif(content.startswith("/")):
        return Button(ActionType.DIVIDE, int(content[1:]))
    elif(content.startswith("*")):
        return Button(ActionType.MULTIPY, int(content[1:]))
    else:
        return Button(ActionType.APPEND, int(content))

def execute_buttons(buttons):
    value = 0
    for button in buttons:
        value = button.do_action(value)
    return value

def main():
    line = get_lines("input.txt")[0]

    buttons = [get_button(raw_button) for raw_button in line.split(" ")] 
    unique_values = {0}

    for i in range(len(buttons)):
        unique_values.add(execute_buttons([buttons[i]]))

        for j in range(len(buttons)):
            unique_values.add(execute_buttons([buttons[i], buttons[j]]))

            for k in range(len(buttons)):
                unique_values.add(execute_buttons([buttons[i], buttons[j], buttons[k]]))

    print(f"sum: {sum(unique_values)}")


if __name__ == "__main__":
    main()