let addBtn = document.getElementById("addBtn");

let taskInput = document.getElementById("taskInput");

let taskList = document.getElementById("taskList");

addBtn.addEventListener("click", addTask);

taskInput.addEventListener("keypress", function(e){

```
if(e.key === "Enter"){
    addTask();
}
```

});

function addTask(){

```
let task = taskInput.value.trim();

if(task === ""){
    alert("Please enter a task");
    return;
}

let li = document.createElement("li");

li.innerHTML = `

    <span>${task}</span>

    <div>

        <button onclick="completeTask(this)">
        ✔
        </button>

        <button onclick="deleteTask(this)">
        ✖
        </button>

    </div>

`;

taskList.appendChild(li);

taskInput.value = "";
```

}

function deleteTask(button){

```
button.parentElement.parentElement.remove();
```

}

function completeTask(button){

```
let text = button.parentElement.previousElementSibling;

text.classList.toggle("completed");
```

}
