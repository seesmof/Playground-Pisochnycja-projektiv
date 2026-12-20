fn main() {
    let age = 21;
    let is_studying = true;
    let rendered_is_studying = if is_studying == true {
        "studying"
    } else {
        "not studying"
    };
    let name = "Oleh";

    print!("Hello. ");
    print!("My name is {}, ", name);
    print!("I am {} years old, and ", age);
    println!("I am {}.", rendered_is_studying);
}
