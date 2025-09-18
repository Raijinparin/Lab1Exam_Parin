
def tower_of_hanoi(disk, source, target, auxiliary):
    if disk == 1:
        print(f"move disk 1 from {source} to {target}")
        return
    tower_of_hanoi(disk - 1, source, auxiliary, target)
    print(f"move disk {disk} from {source} to {target}")
    tower_of_hanoi(disk - 1, auxiliary, target, source)

if __name__ == "__main__":
    disk = int(input("Enter number of disks: "))
    tower_of_hanoi(disk, "A", "C", "B")