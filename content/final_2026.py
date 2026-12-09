"""2026 Fall final, transcribed from the printed questions on photos of pages 1–5."""


def add_final_2026(tf, mc, es):
    short_answers = {}

    def question_key(number):
        return f"f26-q{number:02d}"

    def short_answer(number, zh, en):
        short_answers[question_key(number)] = {"zh": zh, "en": en}

    def judgment(number, chapter, stem, zh, correct, reason_zh, reason_en):
        tf(chapter, question_key(number), stem, correct, reason_zh, "F26", zh, exam={"F26": str(number)})
        short_answer(number, reason_zh, reason_en)

    def choice(number, chapter, stem, zh, correct, options, reason_zh, reason_en):
        english, chinese = map(list, zip(*options))
        mc(chapter, question_key(number), stem, english, correct, reason_zh,
           [""] * len(options), "F26", zh, chinese, exam={"F26": str(number)})
        short_answer(number, reason_zh, reason_en)

    judgment(1, 4, "An interface can specify the method signatures for an ADT.",
             "接口可以规定抽象数据类型（ADT）的操作方法签名。", "T",
             "接口可以用方法签名声明 ADT 提供哪些操作，由具体实现决定操作怎么执行。",
             "An interface specifies an ADT’s operations through method signatures. The implementation determines how those operations work.")
    judgment(2, 4, "A Java List can contain duplicate elements.",
             "Java 的 List 可以包含重复元素。", "T",
             "List 按位置存放元素，可以包含重复值。",
             "A List stores elements by position and can contain duplicates.")
    judgment(3, 4, "A ListIterator supports traversal in both directions.",
             "ListIterator 支持双向遍历。", "T",
             "ListIterator 可以用 next() 向前遍历，用 previous() 向后遍历。",
             "A ListIterator supports traversal in both directions through next() and previous().")
    judgment(4, 5, "A stack follows the first-in, first-out ordering rule.",
             "栈遵循先进先出规则。", "F",
             "栈是后进先出（LIFO），队列是先进先出（FIFO）。",
             "A stack is last in, first out (LIFO). A queue is first in, first out (FIFO).")
    judgment(5, 5, "In a stack, pop() removes and returns the top element.",
             "在栈中，pop() 移除并返回栈顶元素。", "T",
             "对非空栈调用 pop() 会移除并返回栈顶元素，peek() 只查看栈顶。",
             "On a nonempty stack, pop() removes and returns the top element. peek() reads it without removing it.")
    judgment(6, 5, "In a queue, elements are normally added at the rear and removed from the front.",
             "普通队列从队尾添加元素，从队头移除元素。", "T",
             "从队尾入队，从队头出队。",
             "Enqueue at the rear and dequeue from the front.")
    judgment(7, 5, "An array-based stack commonly uses t = -1 to represent an empty stack.",
             "用数组实现栈时，通常用 t = -1 表示空栈。", "T",
             "如果 t 表示零起始数组中的栈顶下标，t = −1 表示空栈。第一个元素的下标是 0。",
             "When t is the top index of a zero-based array stack, t = −1 means the stack is empty. The first element is at index 0.")
    judgment(8, 6, "A set allows duplicate elements.",
             "集合允许重复元素。", "F",
             "Set 不包含重复元素。",
             "A set contains no duplicate elements.")
    judgment(9, 6, "A LinkedHashSet maintains the order in which elements were inserted.",
             "LinkedHashSet 保持元素的插入顺序。", "T",
             "LinkedHashSet 按插入顺序遍历元素。",
             "A LinkedHashSet iterates over its elements in insertion order.")
    judgment(10, 6, "A TreeSet stores elements in sorted order.",
             "TreeSet 按排序顺序存储元素。", "T",
             "TreeSet 按自然顺序或指定比较器对元素排序。",
             "A TreeSet orders its elements by natural ordering or a supplied comparator.")
    judgment(11, 6, "A map stores entries as key-value pairs.",
             "Map 将条目存为键值对。", "T",
             "Map 的每个条目包含一个键及其对应的值。",
             "Each entry in a map consists of a key and its associated value.")
    judgment(12, 6, "A map can store two different values under the same key at the same time.",
             "Map 可以让同一个键同时对应两个不同的值。", "F",
             "同一个键一次只能关联一个值。再次 put 会替换该键对应的值。",
             "A map associates each key with one value at a time. Putting the same key again replaces its value.")
    judgment(13, 6, "A TreeMap supports traversing keys in sorted order.",
             "TreeMap 支持按排序顺序遍历键。", "T",
             "TreeMap 按自然顺序或指定比较器排列键。",
             "A TreeMap iterates over its keys in their natural order or in comparator order.")
    judgment(14, 9, "A hash function maps a key to an index in a hash table.",
             "哈希函数把键映射到哈希表的下标。", "T",
             "哈希函数根据键确定桶下标。不同键仍可能映射到同一桶。",
             "A hash function maps a key to a bucket index. Different keys can still map to the same bucket.")
    judgment(15, 6, "HashSet guarantees that elements are returned in insertion order.",
             "HashSet 保证按元素插入顺序返回元素。", "F",
             "HashSet 不保证遍历顺序。LinkedHashSet 保持插入顺序。",
             "A HashSet provides no iteration-order guarantee. A LinkedHashSet preserves insertion order.")

    choice(16, 9, "In a hash table, how is a key used to find where an entry belongs?",
           "在哈希表中，如何用键确定条目的存放位置？", "A", [
               ("It is converted by a hash function into a bucket index", "用哈希函数将键转换为桶下标"),
               ("It is sorted alphabetically", "按字母顺序对键排序"),
               ("It is compared with every value in the table", "将键与表中每个值比较"),
               ("It is stored as the entry’s value", "将键存为条目的值"),
           ], "对键应用哈希函数，得到条目所属的桶下标。",
           "Apply a hash function to the key to determine its bucket index.")
    choice(17, 1, "What does a recursive method need in order to stop making recursive calls?",
           "递归方法需要什么才能停止递归调用？", "B", [
               ("A constructor", "一个构造方法"),
               ("A base case", "一个基本情形"),
               ("A loop counter", "一个循环计数器"),
               ("A static field", "一个静态字段"),
           ], "递归需要可到达的基本情形。到达后直接返回。",
           "Recursion needs a reachable base case that returns without making another recursive call.")
    choice(18, 4, "Which statement about a List is correct?",
           "下列关于 List 的说法哪项正确？", "B", [
               ("It does not allow repeated elements", "不允许重复元素"),
               ("It stores elements in sequence and allows positions to be specified", "按顺序保存元素，并允许指定位置"),
               ("It always keeps elements sorted", "始终按大小排序"),
               ("It only allows insertion at the beginning", "只能在开头插入"),
           ], "List 是按位置组织的序列，可以按下标访问，也可以包含重复元素。",
           "A List stores elements in sequence and gives access by position. It can contain duplicates.")
    choice(19, 2, "If a method receives an int argument, what does Java pass to its parameter?",
           "如果一个方法接收 int 实参，Java 会传给形参什么？", "A", [
               ("A copy of the value", "值的副本"),
               ("The original variable itself", "原变量本身"),
               ("A reference to the object’s address", "对对象地址的引用"),
               ("A copy of the method", "方法的副本"),
           ], "Java 按值传递。int 形参接收实参值的副本。",
           "Java passes arguments by value. An int parameter receives a copy of the argument’s value.")
    choice(20, 6, "Which collection keeps set elements in the order they were added?",
           "哪一种集合会按添加顺序保存集合元素？", "C", [
               ("TreeSet", "TreeSet"), ("HashSet", "HashSet"),
               ("LinkedHashSet", "LinkedHashSet"), ("SortedSet", "SortedSet"),
           ], "LinkedHashSet 保持插入顺序。TreeSet 按比较规则排序，HashSet 不保证顺序。",
           "LinkedHashSet preserves insertion order. TreeSet sorts its elements, and HashSet guarantees no iteration order.")
    choice(21, 5, "What is the result of calling pop() on a nonempty stack?",
           "对非空栈调用 pop() 会怎样？", "B", [
               ("The bottom item is returned", "返回栈底元素"),
               ("The top item is removed and returned", "移除并返回栈顶元素"),
               ("A new item is added to the top", "在栈顶加入新元素"),
               ("The stack is sorted", "将栈排序"),
           ], "pop() 移除并返回栈顶元素。",
           "pop() removes and returns the top element.")
    choice(22, 3, "Which type can be used as a Java generic argument?",
           "以下哪个类型可以作为 Java 泛型实参？", "C", [
               ("char", "char"), ("double", "double"), ("Integer", "Integer"), ("int", "int"),
           ], "泛型实参必须是引用类型。Integer 是包装类，char、double 和 int 都是基本类型。",
           "A generic type argument must be a reference type. Integer is a wrapper class.")
    choice(23, 2, "What does a class provide in object-oriented programming?",
           "在面向对象编程中，类提供什么？", "A", [
               ("A definition of the fields and methods for objects of that type", "定义该类型对象的字段和方法"),
               ("A memory address for every variable", "每个变量的内存地址"),
               ("A list of values sorted by default", "一个默认已排序的值列表"),
               ("A rule that prevents methods from being called", "一条防止方法被调用的规则"),
           ], "类定义该类型对象的状态（字段）和行为（方法）。",
           "A class defines the fields and methods of objects of that type.")
    choice(24, 4, "Which statement best describes an abstract data type?",
           "哪种说法最准确地描述了抽象数据类型？", "A", [
               ("A specification of data values and the operations available on them", "对数据值及其可用操作的规范"),
               ("A specific arrangement of bytes in memory", "字节在内存中的一种特定排列"),
               ("A Java method that has no parameters", "一个没有参数的 Java 方法"),
               ("A collection that cannot be changed", "一个不可修改的集合"),
           ], "ADT 定义可用的数据值和操作，以及这些操作的行为。具体内存布局由实现决定。",
           "An ADT specifies the data values, available operations, and their behavior. The implementation determines the memory layout.")
    choice(25, 5, "What ordering rule does a queue use?",
           "队列使用什么顺序规则？", "B", [
               ("Last in, first out", "后进先出"), ("First in, first out", "先进先出"),
               ("Highest value first", "值最大的先出"), ("Most recently accessed first", "最近访问的先出"),
           ], "队列遵循先进先出（FIFO），最先入队的元素最先出队。",
           "A queue follows first in, first out (FIFO). The earliest enqueued element leaves first.")
    choice(26, 3, "What does the type argument in ArrayList<String> indicate?",
           "ArrayList<String> 中的类型实参表示什么？", "B", [
               ("The list’s capacity", "列表的容量"),
               ("The type of elements the list is designed to hold", "该列表用于保存的元素类型"),
               ("The list’s starting index", "列表的起始下标"),
               ("The return type of add()", "add() 的返回类型"),
           ], "String 指定列表的元素类型，由编译器检查加入的元素。",
           "String is the element type. The compiler checks that elements added to the list match that type.")
    choice(27, 10, "Before binary search can be applied correctly, what condition must the array meet?",
           "要正确应用二分查找，数组必须满足什么条件？", "A", [
               ("It must be sorted in increasing order", "必须按升序排列"),
               ("It must contain only unique values", "只能包含互不相同的值"),
               ("It must have an odd length", "长度必须是奇数"),
               ("It must contain only integers", "只能包含整数"),
           ], "按课程中升序版本的二分查找，数组必须预先按升序排列。重复值可以存在。",
           "The standard ascending-order binary search requires an array sorted in increasing order. Duplicate values are allowed.")
    choice(28, 5, "What does t = -1 usually mean in an array-based stack?",
           "在数组实现的栈中，t = -1 通常表示什么？", "C", [
               ("The stack has reached capacity", "栈已满"), ("The stack contains one item", "栈内有一个元素"),
               ("The stack is empty", "栈为空"), ("The top item is at index -1", "栈顶元素位于下标 -1"),
           ], "t 是零起始数组的栈顶下标。t = −1 表示当前没有栈顶元素。",
           "If t is the top index, t = −1 means the stack is empty.")
    choice(29, 6, "What happens when put is called with a key that is already in a map?",
           "对 Map 中已经存在的键调用 put 会发生什么？", "B", [
               ("A second entry with the same key is added", "新增第二个使用同一键的条目"),
               ("The value associated with that key is updated", "更新该键对应的值"),
               ("The entire map is cleared", "清空整个 Map"),
               ("The key is converted into a set", "将该键转换成集合"),
           ], "put 会更新已有键所关联的值，条目数保持原样。",
           "put replaces the value associated with the existing key. The number of entries stays the same.")
    choice(30, 2, "What does the this keyword refer to inside an instance method?",
           "实例方法中的 this 关键字指向什么？", "A", [
               ("The current object", "当前对象"),
               ("The superclass constructor", "父类构造方法"),
               ("The method’s return value", "方法的返回值"),
               ("The current package", "当前包"),
           ], "this 引用当前对象，也就是调用此实例方法的对象。",
           "Inside an instance method, this refers to the current object, the receiver of the call.")
    choice(31, 3, "What is one advantage of using generics?",
           "使用泛型的一项优点是什么？", "B", [
               ("They allow primitive types directly as type arguments", "允许直接用基本类型作为类型实参"),
               ("They help catch type errors during compilation", "帮助在编译时发现类型错误"),
               ("They eliminate the need to declare variables", "无需再声明变量"),
               ("They force all objects to use the same class", "强制所有对象使用同一个类"),
           ], "泛型把部分类型错误提前到编译期发现，也减少显式强制类型转换。",
           "Generics help catch type errors at compile time and reduce the need for explicit casts.")
    choice(32, 5, "Where does a queue normally add and remove elements?",
           "普通队列通常在哪一端添加和移除元素？", "B", [
               ("Adds at the front, removes at the rear", "队头添加，队尾移除"),
               ("Adds at the rear, removes at the front", "队尾添加，队头移除"),
               ("Adds and removes at the front", "都在队头"),
               ("Adds and removes at the rear", "都在队尾"),
           ], "入队在队尾，出队在队头。",
           "A queue adds elements at the rear and removes them from the front.")
    choice(33, 4, "What does a ListIterator support?",
           "ListIterator 支持什么操作？", "A", [
               ("Traversing a list in both directions", "沿两个方向遍历列表"),
               ("Preventing duplicate values", "防止重复值"),
               ("Sorting objects automatically", "自动排序对象"),
               ("Converting a list into a map", "将列表转换为 Map"),
           ], "ListIterator 的 next() 和 previous() 支持向前、向后遍历。",
           "A ListIterator traverses a list in both directions using next() and previous().")
    choice(34, 3, "What is a raw type in Java?",
           "Java 中的原始类型（raw type）是什么？", "A", [
               ("A generic type used without naming a specific type argument", "使用时省略具体类型实参的泛型类型"),
               ("A type that holds only primitive values", "只能保存基本类型数值的类型"),
               ("A type with no constructor", "没有构造方法的类型"),
               ("A type that cannot be instantiated", "无法实例化的类型"),
           ], "原始类型是省略类型实参的泛型类型，例如 List。List<String> 是参数化类型。",
           "A raw type is a generic type used without type arguments, such as List. List<String> is parameterized.")
    choice(35, 6, "Which concrete map class keeps its keys in sorted order?",
           "哪个具体的 Map 类会按排序顺序保存键？", "C", [
               ("HashMap", "HashMap"), ("LinkedHashMap", "LinkedHashMap"),
               ("TreeMap", "TreeMap"), ("MapEntry", "MapEntry"),
           ], "TreeMap 按键排序，默认使用键的自然顺序。",
           "TreeMap keeps its keys sorted, using natural ordering by default.")
    choice(36, 1, "How does a recursive method typically continue solving a problem?",
           "递归方法通常怎样继续求解？", "A", [
               ("It applies the same approach to a smaller version of the problem", "用相同的方法求解规模更小的同类问题"),
               ("It repeats the same call with unchanged data", "使用相同数据重复调用"),
               ("It replaces all method calls with a constructor", "用构造方法替换所有方法调用"),
               ("It skips the base case", "跳过基本情形"),
           ], "每次递归求解规模更小的同类问题，直到到达基本情形。",
           "A recursive method applies the same approach to a smaller instance until it reaches a base case.")
    choice(37, 4, "What does an interface generally specify when used to design an ADT?",
           "用接口设计 ADT 时，接口通常规定什么？", "A", [
               ("The operation names and method signatures", "操作名称和方法签名"),
               ("The private memory layout of every implementation", "每种实现的私有内存布局"),
               ("The exact input data for every program", "每个程序的确切输入数据"),
               ("The order in which objects are stored in memory", "对象在内存中的存储顺序"),
           ], "接口通过方法签名规定 ADT 提供哪些操作，具体存储结构由实现决定。",
           "An interface specifies the operation names and method signatures an ADT exposes. Implementations choose the storage layout.")
    choice(38, 6, "What does a set guarantee about its elements?",
           "Set 对其元素提供什么保证？", "B", [
               ("Every element appears at least twice", "每个元素至少出现两次"),
               ("Duplicate elements are not included", "不会包含重复元素"),
               ("Elements are always inserted in sorted order", "总是按排序顺序插入元素"),
               ("Each element must have a matching key", "每个元素必须有对应的键"),
           ], "Set 保证元素不重复。遍历顺序由具体实现决定。",
           "A set guarantees uniqueness. Iteration order depends on its implementation.")
    choice(39, 2, "When a superclass constructor is used by a subclass, which is true?",
           "子类使用父类构造方法时，下列哪项正确？", "B", [
               ("It is inherited automatically as a subclass constructor", "自动继承为子类的构造方法"),
               ("It may be invoked explicitly or implicitly", "可以显式或隐式调用"),
               ("It can only run after all subclass methods finish", "只能在子类所有方法执行完后运行"),
               ("It cannot be called from a subclass", "不能从子类调用"),
           ], "构造方法不会被继承。子类构造时可以显式调用 super(...)，也可以隐式调用可访问的父类无参构造方法。",
           "Constructors are not inherited. A superclass constructor can be invoked explicitly with super(...) or implicitly through an accessible no-argument constructor.")
    choice(40, 5, "Which ordering principle describes a stack?",
           "哪种顺序规则描述了栈？", "B", [
               ("First in, first out", "先进先出"), ("Last in, first out", "后进先出"),
               ("Sorted order", "排序顺序"), ("Insertion order", "插入顺序"),
           ], "栈遵循后进先出（LIFO）。最后入栈的元素先出栈。",
           "A stack follows last in, first out (LIFO). The most recently pushed element is popped first.")
    choice(41, 2, "What information does a class-type variable hold?",
           "类类型变量保存什么信息？", "B", [
               ("The complete object’s contents copied into the variable", "复制到变量中的完整对象内容"),
               ("A reference to the object", "指向对象的引用"),
               ("Only the object’s first field", "只有对象的第一个字段"),
               ("The object’s method list", "对象的方法列表"),
           ], "类类型变量保存对象引用，也可能是 null。",
           "A class-type variable holds a reference to an object, or null.")
    choice(42, 9, "What role does a hash function play?",
           "哈希函数起什么作用？", "A", [
               ("It maps keys to indexes in a table", "把键映射为表的下标"),
               ("It sorts values in ascending order", "按升序排列值"),
               ("It prevents objects from being stored", "阻止对象被存储"),
               ("It changes each key into a duplicate value", "把每个键变成重复的值"),
           ], "哈希函数把键映射到哈希表的桶下标。",
           "A hash function maps keys to bucket indexes in the hash table.")
    choice(43, 6, "What is a collection in the Java Collections Framework?",
           "在 Java 集合框架中，collection 是什么？", "A", [
               ("A container holding a group of objects", "保存一组对象的容器"),
               ("A method that converts primitives to objects", "将基本类型转换成对象的方法"),
               ("A class that stores a single memory address", "存储单个内存地址的类"),
               ("An operation that always sorts elements", "总会排序元素的操作"),
           ], "Collection 是表示一组对象（元素）的容器，例如 List、Set 和 Queue。",
           "A collection is a container that represents a group of objects called elements.")
    choice(44, 3, "Where is a generic method’s type parameter declared?",
           "泛型方法的类型参数声明在哪里？", "A", [
               ("Before its return type in the method header", "在方法头中，位于返回类型之前"),
               ("After the method’s closing brace", "位于方法的右花括号之后"),
               ("Inside the method body only", "只在方法体内"),
               ("After the class name in every case", "始终位于类名之后"),
           ], "泛型方法的 <T> 写在方法头的返回类型前，例如 public static <T> T id(T x)。",
           "A generic method declares its type parameter before the return type, as in public static <T> T id(T x).")
    choice(45, 1, "What is the base case’s main job in recursion?",
           "基本情形在递归中的主要作用是什么？", "B", [
               ("To make the method call itself again", "让方法再次调用自己"),
               ("To end the recursive process", "终止递归过程"),
               ("To sort the recursive calls", "对递归调用排序"),
               ("To save the result in a queue", "把结果存入队列"),
           ], "基本情形直接得到结果，终止这一分支的递归调用。",
           "The base case terminates the recursion by returning directly.")

    es(5, question_key(46), "Explain the FIFO rule used by a queue.", "", "F26",
       "解释队列使用的 FIFO 规则。", exam={"F26": "46"})
    short_answer(46, "FIFO 是先进先出。元素从队尾入队、从队头出队，因此最早入队的元素最早出队。",
                 "FIFO means first in, first out. Elements enter at the rear and leave at the front, so the earliest enqueued element is removed first.")
    es(5, question_key(47), "Trace the contents and removal order after enqueuing A, B, C, D, and E, then performing one dequeue.",
       "", "F26", "依次将 A、B、C、D 和 E 入队，再执行一次出队。写出队列内容和移除顺序。",
       exam={"F26": "47"})

    return short_answers
