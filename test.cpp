using System;

namespace OOPDemo
{
    // 1️⃣ Abstraction (Abstract Class)
    abstract class Animal
    {
        // Encapsulation (private field)
        private string name;

        // Constructor
        public Animal(string name)
        {
            this.name = name;
        }

        // Public method to access private field
        public string GetName()
        {
            return name;
        }

        // Abstract method (must be implemented in derived class)
        public abstract void MakeSound();

        // Virtual method (can be overridden)
        public virtual void Sleep()
        {
            Console.WriteLine($"{name} is sleeping...");
        }
    }

    // 2️⃣ Inheritance
    class Dog : Animal
    {
        public Dog(string name) : base(name) { }

        // 3️⃣ Polymorphism (Method Overriding)
        public override void MakeSound()
        {
            Console.WriteLine($"{GetName()} says: Woof!");
        }

        public override void Sleep()
        {
            Console.WriteLine($"{GetName()} is sleeping in the kennel.");
        }
    }

    class Cat : Animal
    {
        public Cat(string name) : base(name) { }

        public override void MakeSound()
        {
            Console.WriteLine($"{GetName()} says: Meow!");
        }
    }

    class Program
    {
        static void Main(string[] args)
        {
            // Polymorphism (Base class reference)
            Animal dog = new Dog("Buddy");
            Animal cat = new Cat("Whiskers");

            dog.MakeSound();
            dog.Sleep();

            cat.MakeSound();
            cat.Sleep();

            Console.ReadLine();
        }
    }
}