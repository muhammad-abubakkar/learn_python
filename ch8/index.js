const person = {
  name: "Umer",
  age: 32,
  sayHi: function () {
    return "hi"
  },
  greet: function() {
    console.log(`${this.sayHi()}, ${this.name}`)
  }
}

const doubleAge = person.age * 2
person.name
person.greet();