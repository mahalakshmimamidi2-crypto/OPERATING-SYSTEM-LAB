Linux File Permissions
1. Introduction to Linux File Permissions
Linux is a multi-user operating system. File permissions provide security by controlling who can read, write or execute files and directories.
Types of File Permissions
Permission	Symbol	Value	Description
Read	r	4	View file contents
Write	w	2	Modify file contents
Execute	x	1	Execute a file or script
No permission	-	0	No access
2. File Permission Commands
S.No.	Command	Main Purpose	Syntax
1	ls -l	Displays file permissions and ownership	ls -l [filename]
2	chmod Symbolic	Changes permissions using symbols	chmod [category][operator][permission] filename
3	chmod Octal	Changes permissions using numbers	chmod octal_value filename
4	chown	Changes file ownership	chown owner:group filename
5	umask	Controls default permissions	umask [mask_value]
3. ls -l – List File Permissions
Description: The ls -l command displays detailed information about a file, including its permissions, owner, group, size and modification date.
Syntax:
ls -l [filename]
Examples:
ls -l
ls -l file1.txt
Sample Output:
-rw-r--r-- 1 user user 33 Nov 24 19:30 file1.txt
Explanation:
•	- – Regular file.
•	rw- – Owner has read and write permissions.
•	r-- – Group has read permission.
•	r-- – Others have read permission.
•	user – File owner and group.
•	33 – File size in bytes.
•	file1.txt – File name.
4. chmod – Change File Permissions (Symbolic Method)
Description: The chmod command stands for Change Mode. It is used to add, remove or assign permissions to files and directories.
Syntax:
chmod [category][operator][permission] filename
Symbols
Category	Operator	Permission
u – User	+ – Add	r – Read
g – Group	- – Remove	w – Write
o – Others	= – Assign exact	x – Execute
a – All		
Examples:
Command	Description
chmod u+x file1.txt	Adds execute permission to owner
chmod g+w file1.txt	Adds write permission to group
chmod o-r file1.txt	Removes read permission from others
chmod u=rwx file1.txt	Assigns all permissions to owner
Practical Example:
chmod 644 file1.txt
chmod u+x file1.txt
ls -l file1.txt
Output:
-rwxr--r--
Explanation: Execute permission is added to the owner while the existing permissions of group and others remain unchanged.
5. chmod – Change File Permissions (Octal Method)
Description: In the octal method, permissions are represented using numbers. The values of read, write and execute permissions are added to obtain the final permission number.
Permission Values
Value	Calculation	Permission
0	0	---
1	1	--x
2	2	-w-
3	2+1	-wx
4	4	r--
5	4+1	r-x
6	4+2	rw-
7	4+2+1	rwx
Syntax:
chmod octal_value filename
Examples:
Command	Permission Output	Description
chmod 777 file1.txt	-rwxrwxrwx	Everyone gets all permissions
chmod 755 file1.txt	-rwxr-xr-x	Owner gets all; others get read and execute
chmod 644 file1.txt	-rw-r--r--	Owner gets read and write; others get read
chmod 600 file1.txt	-rw-------	Only owner gets read and write
Practical Example:
chmod 644 file1.txt
ls -l file1.txt
Output:
-rw-r--r--
Explanation: The owner gets read and write permissions, while group and others get only read permission.
6. Effect of Read, Write and Execute Permissions
Description: File permissions determine whether a user can read, modify or execute a file.
A. Read Permission
chmod 200 file1.txt
cat file1.txt
Output: Permission denied.
Restore permission:
chmod u+r file1.txt
B. Write Permission
chmod 444 file1.txt
echo "New Line" >> file1.txt
Output: Permission denied.
Restore permission:
chmod u+w file1.txt
C. Execute Permission
Create a script and remove its execute permission:
echo -e '#!/bin/bash\necho "Welcome to OS Lab"' > hello.sh
chmod 644 hello.sh
./hello.sh
Output: Permission denied.
Add execute permission:
chmod u+x hello.sh
./hello.sh
Output:
Welcome to OS Lab
Explanation: Read allows viewing, write allows modifying and execute allows running a script.
7. chown – Change File Ownership
Description: The chown command stands for Change Owner. It is used to change the owner or group associated with a file or directory.
Syntax:
chown [options] owner:group filename
Examples:
Command	Description
sudo chown root file1.txt	Changes owner to root
sudo chown root:root file1.txt	Changes owner and group to root
sudo chown :root file1.txt	Changes only the group to root
sudo chown -R root:root Test	Changes ownership recursively
Practical Example:
ls -l file1.txt
sudo chown root:root file1.txt
ls -l file1.txt
Explanation: The owner and group of the file are changed to root. The sudo command provides administrator privileges.
Additional Commands:
Command	Purpose
whoami	Displays current username
id	Displays user and group information
8. umask – Default File Permissions
Description: The umask command stands for User File Creation Mask. It controls the default permissions of newly created files and directories.
Syntax:
umask [mask_value]
Default Base Permissions
Type	Base Permission
File	666
Directory	777
Examples:
•	umask – Displays the current umask value.
•	umask -S – Displays permissions in symbolic form.
•	umask 022 – Sets the umask value to 022.
Practical Example:
umask 022
touch sample1.txt
mkdir Folder1
ls -ld sample1.txt Folder1
Output:
drwxr-xr-x Folder1
-rw-r--r-- sample1.txt
Explanation: With umask 022, newly created files get permission 644 and directories get permission 755.
