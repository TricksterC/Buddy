#include <chrono>
#include <memory>
#include "rclcpp/rclcpp.hpp"
#include "geometry_msgs/msg/twist.hpp"

using namespace std::chrono_literals;

class CmdVelWatchdog : public rclcpp::Node
{
public:
  CmdVelWatchdog() : Node("cmd_vel_watchdog")
  {
    timeout_ = rclcpp::Duration::from_seconds(
      declare_parameter<double>("timeout_s", 0.5));

    auto qos = rclcpp::QoS(1).reliable();

    pub_ = create_publisher<geometry_msgs::msg::Twist>("cmd_vel_safe", qos);
    sub_ = create_subscription<geometry_msgs::msg::Twist>(
      "cmd_vel", qos,
      [this](const geometry_msgs::msg::Twist & msg) { on_cmd(msg); });
    timer_ = create_wall_timer(50ms, [this]() { on_timer(); });

    last_cmd_time_ = now();
  }

private:
  void on_cmd(const geometry_msgs::msg::Twist & msg)
  {
    // TODO 1: remember when this command arrived, then pass it through.
    
  }
ros2 pkg create buddy_safety --build-type ament_cmake \
  --dependencies rclcpp geometry_msgs --node-name cmd_vel_watchdog
  void on_timer()
  {
    // TODO 2: if no command for longer than timeout_, publish a zero Twist.
    // TODO 3: log ONCE when commands go stale and once when they resume,
    //         not every 50 ms. (Hint: the stale_ flag; RCLCPP_WARN / RCLCPP_INFO.)
  }

  rclcpp::Publisher<geometry_msgs::msg::Twist>::SharedPtr pub_;
  rclcpp::Subscription<geometry_msgs::msg::Twist>::SharedPtr sub_;
  rclcpp::TimerBase::SharedPtr timer_;
  rclcpp::Time last_cmd_time_;
  rclcpp::Duration timeout_{0, 0};
  bool stale_{true};
};

int main(int argc, char ** argv)
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<CmdVelWatchdog>());
  rclcpp::shutdown();
  return 0;
}
