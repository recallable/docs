### 规划行程

~~~python
from langchain.agents import initialize_agent, Tool
from langchain.llms import OpenAI


def plan_trip(location, duration, budget):
    # 这里可以调用旅游相关的 API 或数据库，根据用户输入的地点、时长和预算规划行程
    # 例如，调用旅游攻略 API 或查询旅游景点数据库
    print(f"Planning a trip to {location} for {duration} days with a budget of {budget}")
    return "Here is your customized trip plan..."


def book_hotel(location, check_in, check_out):
    # 调用酒店预订 API 进行酒店预订
    print(f"Booking a hotel in {location} from {check_in} to {check_out}")
    return "Hotel booked successfully."


def book_flight(origin, destination, departure_date, return_date):
    # 调用航班预订 API 进行航班预订
    print(f"Booking a flight from {origin} to {destination} on {departure_date} and returning on {return_date}")
    return "Flight booked successfully."


def recommend_attractions(location):
    # 调用旅游景点推荐 API 或查询数据库推荐景点
    print(f"Recommending attractions in {location}")
    return "Here are some attractions you might like..."


# 定义工具
tools = [
    Tool(
        name="PlanTrip",
        func=plan_trip,
        description="Plan a trip based on location, duration, and budget. Takes location, duration, and budget as input."
    ),
    Tool(
        name="BookHotel",
        func=book_hotel,
        description="Book a hotel at a given location for a given check-in and check-out date. Takes location, check-in date, and check-out date as input."
    ),
    Tool(
        name="BookFlight",
        func=book_flight,
        description="Book a flight from origin to destination for given departure and return dates. Takes origin, destination, departure date, and return date as input."
    ),
    Tool(
        name="RecommendAttractions",
        func=recommend_attractions,
        description="Recommend attractions at a given location. Takes location as input."
    )
]


# 初始化 LangChain Agent
llm = OpenAI(temperature=0)
agent = initialize_agent(tools, llm, agent="zero-shot-react-description", verbose=True)


# 示例使用
def main():
    # 规划行程
    trip_plan = agent.run("PlanTrip Paris 5 2000")
    print(trip_plan)
    # 预订酒店
    hotel_booking = agent.run("BookHotel Paris 2024-01-01 2024-01-05")
    print(hotel_booking)
    # 预订航班
    flight_booking = agent.run("BookFlight New York Paris 2024-01-01 2024-01-05")
    print(flight_booking)
    # 推荐景点
    attractions = agent.run("RecommendAttractions Paris")
    print(attractions)


if __name__ == "__main__":
    main()
~~~

- 工具定义

  ：

  - `plan_trip`：根据用户提供的地点、旅行时长和预算，调用旅游相关 API 或数据库，规划行程。
  - `book_hotel`：根据位置和入住 / 退房日期，调用酒店预订 API 预订酒店。
  - `book_flight`：根据出发地、目的地和出发 / 返回日期，调用航班预订 API 预订航班。
  - `recommend_attractions`：根据位置，调用景点推荐 API 或数据库推荐景点。

- Agent 初始化

  ：

  - 使用 `OpenAI` 作为语言模型，并将工具列表传递给智能体。

- 示例使用

  ：

  - 通过智能体调用不同工具，为用户规划行程、预订酒店、预订航班和推荐景点。

### 客户服务

~~~python
from langchain.agents import initialize_agent, Tool
from langchain.llms import OpenAI


def answer_question(question):
    # 调用问答 API 或查询知识库回答用户的问题
    print(f"Answering question: {question}")
    return "Here is the answer to your question..."


def handle_complaint(complaint):
    # 处理用户投诉，可能涉及到将投诉发送给客服人员或记录投诉
    print(f"Handling complaint: {complaint}")
    return "Your complaint has been recorded."


def provide_travel_tips(location):
    # 提供旅游地点的旅行小贴士
    print(f"Providing travel tips for {location}")
    return "Here are some travel tips for your destination..."


# 定义工具
tools = [
    Tool(
        name="AnswerQuestion",
        func=answer_question,
        description="Answer user's travel-related questions. Takes a question as input."
    ),
    Tool(
        name="HandleComplaint",
        func=handle_complaint,
        description="Handle user's complaint. Takes the complaint content as input."
    ),
    Tool(
        name="ProvideTravelTips",
        func=provide_travel_tips,
        description="Provide travel tips for a given location. Takes location as input."
    )
]


# 初始化 LangChain Agent
llm = OpenAI(temperature=0)
agent = initialize_agent(tools, llm, agent="zero-shot-react-description", verbose=True)


# 示例使用
def main():
    # 回答用户问题
    answer = agent.run("AnswerQuestion What is the best time to visit Paris?")
    print(answer)
    # 处理用户投诉
    complaint_result = agent.run("HandleComplaint The hotel room was dirty.")
    print(complaint_result)
    # 提供旅行小贴士
    tips = agent.run("ProvideTravelTips Paris")
    print(tips)


if __name__ == "__main__":
    main()
~~~

- 工具定义

  ：

  - `answer_question`：调用问答 API 或查询知识库，回答用户的旅游相关问题。
  - `handle_complaint`：处理用户投诉，将投诉信息发送给客服人员或记录投诉。
  - `provide_travel_tips`：为用户提供旅游地点的旅行小贴士。

- Agent 初始化

  ：

  - 结合语言模型和工具列表创建智能体。

- 示例使用

  ：

  - 智能体可以处理用户的问题、投诉和提供旅行小贴士。

### 线路推荐

~~~python
from langchain.agents import initialize_agent, Tool
from langchain.llms import OpenAI


def recommend_destinations(preferences):
    # 根据用户的偏好推荐旅游目的地
    print(f"Recommending destinations based on preferences: {preferences}")
    return "Here are some recommended destinations..."


def recommend_activities(destination):
    # 根据目的地推荐旅游活动
    print(f"Recommending activities in {destination}")
    return "Here are some recommended activities..."


def recommend_restaurants(destination):
    # 根据目的地推荐餐厅
    print(f"Recommending restaurants in {destination}")
    return "Here are some recommended restaurants..."


# 定义工具
tools = [
    Tool(
        name="RecommendDestinations",
        func=recommend_destinations,
        description="Recommend travel destinations based on user preferences. Takes user preferences as input."
    ),
    Tool(
        name="RecommendActivities",
        func=recommend_activities,
        description="Recommend activities at a given destination. Takes destination as input."
    ),
    Tool(
        name="RecommendRestaurants",
        func=recommend_restaurants,
        description="Recommend restaurants at a given destination. Takes destination as input."
    )
]


# 初始化 LangChain Agent
llm = OpenAI(temperature=0)
agent = initialize_agent(tools, llm, agent="zero-shot-react-description", verbose=True)


# 示例使用
def main():
    # 推荐旅游目的地
    destinations = agent.run("RecommendDestinations beach and adventure")
    print(destinations)
    # 推荐活动
    activities = agent.run("RecommendActivities Hawaii")
    print(activities)
    # 推荐餐厅
    restaurants = agent.run("RecommendRestaurants Paris")
    print(restaurants)


if __name__ == "__main__":
    main()
~~~

- 工具定义

  ：

  - `recommend_destinations`：根据用户的偏好推荐旅游目的地。
  - `recommend_activities`：根据目的地推荐旅游活动。
  - `recommend_restaurants`：根据目的地推荐餐厅。

- Agent 初始化

  ：

  - 结合语言模型和工具列表创建智能体。

- 示例使用

  ：

  - 智能体根据用户的偏好或特定目的地推荐旅游目的地、活动和餐厅。