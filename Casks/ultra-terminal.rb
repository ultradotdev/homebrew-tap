cask "ultra-terminal" do
  version "0.5.2"
  sha256 "3a33e6fc4175cb4d2fba12224667da4cec2366a2595f61f9394268752413101a"

  url "https://github.com/ultradotdev/ultra-terminal/releases/download/v#{version}/Ultra-Terminal-#{version}-arm64.dmg"
  name "Ultra Terminal"
  desc "Terminal with project workspaces, file editing, Git and agent sessions"
  homepage "https://github.com/ultradotdev/ultra-terminal"

  depends_on arch: :arm64
  depends_on macos: :ventura

  app "Ultra Terminal.app"
end
