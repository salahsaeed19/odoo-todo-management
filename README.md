# Odoo To-Do Management Module

A beginner-friendly **Odoo ERP module** for managing a simple To-Do List.  
This project was developed as a training exercise to practice creating models, views, menus, and using chatter in Odoo.

---

## 📂 Module Structure

```
todo_management/
├── init.py
├── manifest.py
├── models/
│   ├── init.py
│   └── todo_task.py
├── security/
│   └── ir.model.access.csv
├── static/
│   └── description/
│       └── icon.png
└── views/
├── todo_menu.xml
└── todo_task_views.xml
Todo_Task_Data.csv
README.md
```

---

## ✨ Features
- **To-Do Model**: Manage tasks with fields (Task Name, Assign To, Description, Due Date, Status).  
- **List View**: Display all tasks with key information.  
- **Form View**: Add and edit tasks easily.  
- **Search View**: Filter by status, group by user, due date, or status, and search tasks by name.  
- **Menu Item**: Accessible under the main menu *To-Do → All Tasks*.  
- **Chatter**: Track communications and activities using Odoo chatter.

---

## 🚀 Installation
1. Copy the module folder `todo_management` into your Odoo addons directory.  
2. Restart the Odoo server.  
3. Update the app list from Odoo interface.  
4. Install the module **To-Do Management**.  

---

## 📸 Screenshots
<img width="1918" height="903" alt="task1" src="https://github.com/user-attachments/assets/bd6d13d6-c062-42f4-8a8d-9e6a0b62fb2f" />

<img width="1918" height="901" alt="task2" src="https://github.com/user-attachments/assets/485af37d-25f3-4eb7-8365-e41a910f3d2e" />

---

## 👤 Author
**Eng. Salah ElDin Saeed Abu Saif**  
[GitHub Profile](https://github.com/salahsaeed19)
