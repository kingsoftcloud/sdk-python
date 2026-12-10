import json

from ksyun.common.exception.ksyun_sdk_exception import KsyunSDKException
from ksyun.common.abstract_client import AbstractClient


class AicpClient(AbstractClient):
    _apiVersion = '2026-04-01'
    _endpoint = 'aicp.api.ksyun.com'
    _service = 'aicp'
    def CreateSandboxTemplate(self, request):
        """创建沙箱模板
        :param request: Request instance for CreateSandboxTemplate.
        :type request: :class:`ksyun.client.aicp.v20260401.models.CreateSandboxTemplateRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("CreateSandboxTemplate", params, "application/json")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def UpdateSandboxTemplate(self, request):
        """更新沙箱模板
        :param request: Request instance for UpdateSandboxTemplate.
        :type request: :class:`ksyun.client.aicp.v20260401.models.UpdateSandboxTemplateRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("UpdateSandboxTemplate", params, "application/json")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def DeleteSandboxInstance(self, request):
        """删除沙箱实例
        :param request: Request instance for DeleteSandboxInstance.
        :type request: :class:`ksyun.client.aicp.v20260401.models.DeleteSandboxInstanceRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("DeleteSandboxInstance", params, "application/x-www-form-urlencoded")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def GetSandboxInstance(self, request):
        """获取沙箱实例信息
        :param request: Request instance for GetSandboxInstance.
        :type request: :class:`ksyun.client.aicp.v20260401.models.GetSandboxInstanceRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("GetSandboxInstance", params, "application/x-www-form-urlencoded")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def GetSandboxInstanceList(self, request):
        """查询沙箱实例列表
        :param request: Request instance for GetSandboxInstanceList.
        :type request: :class:`ksyun.client.aicp.v20260401.models.GetSandboxInstanceListRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("GetSandboxInstanceList", params, "application/x-www-form-urlencoded")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def GetSandboxTemplateList(self, request):
        """查询沙箱模板列表
        :param request: Request instance for GetSandboxTemplateList.
        :type request: :class:`ksyun.client.aicp.v20260401.models.GetSandboxTemplateListRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("GetSandboxTemplateList", params, "application/x-www-form-urlencoded")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def StartSandboxInstance(self, request):
        """启动沙箱实例
        :param request: Request instance for StartSandboxInstance.
        :type request: :class:`ksyun.client.aicp.v20260401.models.StartSandboxInstanceRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("StartSandboxInstance", params, "application/json")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def DeleteSandboxTemplate(self, request):
        """删除沙箱模板
        :param request: Request instance for DeleteSandboxTemplate.
        :type request: :class:`ksyun.client.aicp.v20260401.models.DeleteSandboxTemplateRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("DeleteSandboxTemplate", params, "application/x-www-form-urlencoded")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def GetSandboxTemplate(self, request):
        """获取沙箱模板详情
        :param request: Request instance for GetSandboxTemplate.
        :type request: :class:`ksyun.client.aicp.v20260401.models.GetSandboxTemplateRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("GetSandboxTemplate", params, "application/x-www-form-urlencoded")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def GetPublicImageList(self, request):
        """获取公共镜像列表
        :param request: Request instance for GetPublicImageList.
        :type request: :class:`ksyun.client.aicp.v20260401.models.GetPublicImageListRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("GetPublicImageList", params, "application/x-www-form-urlencoded")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def UpdateSandboxInstance(self, request):
        """更新沙箱实例
        :param request: Request instance for UpdateSandboxInstance.
        :type request: :class:`ksyun.client.aicp.v20260401.models.UpdateSandboxInstanceRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("UpdateSandboxInstance", params, "application/x-www-form-urlencoded")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def CreateImageCache(self, request):
        """创建镜像缓存
        :param request: Request instance for CreateImageCache.
        :type request: :class:`ksyun.client.aicp.v20260401.models.CreateImageCacheRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("CreateImageCache", params, "application/json")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def GetImageCacheList(self, request):
        """查询镜像缓存列表
        :param request: Request instance for GetImageCacheList.
        :type request: :class:`ksyun.client.aicp.v20260401.models.GetImageCacheListRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("GetImageCacheList", params, "application/x-www-form-urlencoded")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def DeleteImageCache(self, request):
        """删除镜像缓存
        :param request: Request instance for DeleteImageCache.
        :type request: :class:`ksyun.client.aicp.v20260401.models.DeleteImageCacheRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("DeleteImageCache", params, "application/json")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def CreateSandboxSnapshot(self, request):
        """基于沙箱实例创建快照
        :param request: Request instance for CreateSandboxSnapshot.
        :type request: :class:`ksyun.client.aicp.v20260401.models.CreateSandboxSnapshotRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("CreateSandboxSnapshot", params, "application/json")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def DeleteSandboxSnapshot(self, request):
        """删除沙箱快照
        :param request: Request instance for DeleteSandboxSnapshot.
        :type request: :class:`ksyun.client.aicp.v20260401.models.DeleteSandboxSnapshotRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("DeleteSandboxSnapshot", params, "application/json")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def UpdateSandboxSnapshot(self, request):
        """修改快照信息
        :param request: Request instance for UpdateSandboxSnapshot.
        :type request: :class:`ksyun.client.aicp.v20260401.models.UpdateSandboxSnapshotRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("UpdateSandboxSnapshot", params, "application/json")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def GetSnapshotSourceInstance(self, request):
        """查询快照原实例
        :param request: Request instance for GetSnapshotSourceInstance.
        :type request: :class:`ksyun.client.aicp.v20260401.models.GetSnapshotSourceInstanceRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("GetSnapshotSourceInstance", params, "application/x-www-form-urlencoded")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def StartSandboxInstanceSnapshot(self, request):
        """基于快照启动沙箱实例
        :param request: Request instance for StartSandboxInstanceSnapshot.
        :type request: :class:`ksyun.client.aicp.v20260401.models.StartSandboxInstanceSnapshotRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("StartSandboxInstanceSnapshot", params, "application/json")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def PauseSandboxInstance(self, request):
        """暂停沙箱实例
        :param request: Request instance for PauseSandboxInstance.
        :type request: :class:`ksyun.client.aicp.v20260401.models.PauseSandboxInstanceRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("PauseSandboxInstance", params, "application/json")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def ResumeSandboxInstance(self, request):
        """恢复沙箱实例
        :param request: Request instance for ResumeSandboxInstance.
        :type request: :class:`ksyun.client.aicp.v20260401.models.ResumeSandboxInstanceRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("ResumeSandboxInstance", params, "application/json")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def CreateSandboxInstanceCommit(self, request):
        """创建沙箱镜像提交任务
        :param request: Request instance for CreateSandboxInstanceCommit.
        :type request: :class:`ksyun.client.aicp.v20260401.models.CreateSandboxInstanceCommitRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("CreateSandboxInstanceCommit", params, "application/json")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


    def GetSandboxInstanceCommit(self, request):
        """查询沙箱镜像提交任务
        :param request: Request instance for GetSandboxInstanceCommit.
        :type request: :class:`ksyun.client.aicp.v20260401.models.GetSandboxInstanceCommitRequest`
        """
        try:
            params = request._serialize()
            body = self.call_judge("GetSandboxInstanceCommit", params, "application/json")
            response = json.loads(body)
            if "Error" not in response:
                return body
            else:
                code = response["Error"]["Code"]
                message = response["Error"]["Message"]
                req_id = response["RequestId"]
                raise KsyunSDKException(code, message, req_id)
        except Exception as e:
            if isinstance(e, KsyunSDKException):
                raise
            else:
                raise KsyunSDKException(message=str(e))


