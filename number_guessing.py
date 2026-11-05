from rich.prompt import Prompt
import random
from rich.console import Console

prompt=Prompt()
console=Console()

range_list = str(random.randint(1,100))

guess_list = [str(i) for i in range(1,100)]


attempt_left =3 

console.print(f"I am thinking of a number between [cyan]1 and 100[/cyan].")
console.print(f"You have [bold yellow]{attempt_left} tries[/bold yellow] to get it right.\n")


while attempt_left > 0:
    ask = prompt.ask(f"Take a guess ([yellow]{attempt_left} left[/yellow])",choices=guess_list)
    
    if ask == range_list:
        console.print(f" [bold green]You guessed it right![/bold green] You win!")
        break;
    
    else:
        attempt_left -=1
        
        if attempt_left > 0 :
            console.print(f"you have remaining attempt left {attempt_left}.Please retry")
        else:
            console.print(f"Your chances finish")
        
        

